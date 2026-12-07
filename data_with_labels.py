import json
import ast


# 1. Open and load the JSON file
with open('hinglishNorm.json', 'r', encoding='utf-8') as file:
    data = json.load(file)



labeled_data=[]
count=1

english_data=[]
hindi_data=[]

# 2. Traverse the list of objects
for item in data:
    # Access each key directly
    item_id = item['id']
    input_text = item['inputText']
    normalized_text = item['normalizedText']

    print(item_id)

    # Note: In your JSON, "tags" is formatted as a string representation of a list 
    # (e.g., "['Hindi', 'Hindi', 'Hindi']"). 
    tags_string = item['tags']
        
    # If you want to convert that string back into a real Python list, use ast.literal_eval:
    tags_list = ast.literal_eval(tags_string)


    #Eliminate all the pairs with different word length for ease of filtering (sentences with split and joined words are not considered)
    if len(input_text.split())!=len(normalized_text.split()):
        continue

    #Ignore pairs with same raw and normalized text
    if(input_text==normalized_text):
        continue

    
    #only take pairs with sufficient length (word lenght> 5)
    #Also considering only pairs with atleast 1 Hinglish word (1 hindi word written in latin script)
    if len(input_text.split())>5:

        #checks tags for each word and if no hindi tage is found we skip that pair
        hindi=False
        for tag in tags_list:
            if tag=='Hindi':
                hindi=True
                break
        
        entry=[count,input_text,normalized_text,hindi]
        labeled_data.append(entry)
        if hindi==False:
            english_data.append(entry)
        else:
            hindi_data.append(entry)
        count+=1
    
                
    
    


import csv

with open("Dataset/02 data_with_hindi_labels.csv", mode="w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["SNo","raw","normalized","Hindi"])  # Column headers
    writer.writerows(labeled_data)

with open("Dataset/03 Filtered_hindi_data.csv", mode="w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["SNo","raw","normalized","Hindi"])  # Column headers
    writer.writerows(hindi_data)

with open("Dataset/04 Filtered_english_data.csv", mode="w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["SNo","raw","normalized","Hindi"])  # Column headers
    writer.writerows(english_data)
    


