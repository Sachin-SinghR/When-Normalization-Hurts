import json
import ast


# 1. Open and load the JSON file
with open('hinglishNorm.json', 'r', encoding='utf-8') as file:
    data = json.load(file)


dict={}

freq={}

leftover=[]

# 2. Traverse the list of objects
for item in data:
    # Access each key directly
    item_id = item['id']
    input_text = item['inputText'].split()
    normalized_text = item['normalizedText'].split()

    # Note: In your JSON, "tags" is formatted as a string representation of a list 
    # (e.g., "['Hindi', 'Hindi', 'Hindi']"). 
    tags_string = item['tags']
        
    # If you want to convert that string back into a real Python list, use ast.literal_eval:
    tags_list = ast.literal_eval(tags_string)

    
    if len(input_text)!=len(normalized_text):
        leftover.append(item)
        continue
    
    for varient,normalized,tag in zip(input_text,normalized_text,tags_list):

        if freq.get(normalized):
            freq[normalized]+=1
        else:
            freq[normalized]=1
            
        if varient!=normalized:

            lst=dict.get(normalized)

            if(lst==None):
                if tag=="Typo":
                    dict[normalized]=[1,[],[varient]]
                else:
                    dict[normalized]=[1,[varient],[]]
            else:
                found=False
                for word in lst[1]+lst[2]:
                    if word==varient:
                        found=True
                if not found:
                    dict[normalized][0]+=1

                    if tag=='Typo':      
                        dict[normalized][2].append(varient)
                    else:
                        dict[normalized][1].append(varient)

    
                
    
    


print(len(leftover))


import csv
fieldnames = ["word", "freq"]

with open("frequency.csv", mode="w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Item", "Frequency"])  # Column headers
    writer.writerows(freq.items())

with open("varients.csv", mode="w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Item", "varients"])  # Column headers
    writer.writerows(dict.items())