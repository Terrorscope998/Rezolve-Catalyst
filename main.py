import csv
import json

from shoe_extractor_simple import extract


def assess_products():
    with open("products_database.csv", mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)

        next(reader) 
        
        data = {}

        for row in reader:
            description = row[3]
            rubric = extract(description)
        

            key = f"{row[0]} {row[1]}"

            # Put rubric under the product name
            data[key] = rubric

            # counter = 0
            # for rubric_key in rubric:
            #     if rubric[rubric_key]:
            #         counter += 1

            # print(f"{key} score: {counter}/{len(rubric)}")

    # Save everything after processing all rows
    with open("product_rubric.json", mode="w") as file:
        json.dump(data, file, indent=4)

    print("Assessment completed.")
       



    
def rate_products():
    with open("product_rubric.json", "r") as file:
        data = json.load(file)

    for key, rubric in data.items():
        counter = sum(value is not None for value in rubric.values())
        print(f"{key} score: {counter}/{len(rubric)}")




def to_database():
    with open("product_rubric.json", "r") as file:
        rubric_data = json.load(file)

    with open("products_database.csv", mode="r", encoding='ascii', errors='ignore') as file:
        website_data = csv.reader(file)

        next(website_data)
        data = []
        
        for row in website_data:
            new_entry = {
                "brand": row[0],
                "name": row[1],
                "price": row[2],
                "rubric": rubric_data[f"{row[0]} {row[1]}"]
             }
            data.append(new_entry)

    with open("AI_database.json", mode="w") as file:
        json.dump(data, file, indent=4)

    print("Packaged for database.")




def to_client():
    with open("product_rubric.json", "r") as file:
        rubric_data = json.load(file)

    with open("products_database.csv", mode="r", encoding='ascii', errors='ignore') as file:
        website_data = csv.reader(file)

        next(website_data)
        data = []
        
        # Calculate scores
        def calculate_score(product_rubric):
            counter = sum(value is not None for value in product_rubric.values())
            return(f"{counter}/{len(product_rubric)}")

        # Missing rubrics
        def missing_rubric(product_rubric):
            missing_items = []
            for rubric_key in product_rubric:
                if not product_rubric[rubric_key]:
                    missing_items.append(rubric_key)
            if not missing_items:
                missing_items.append("No missing rubrics.")
            return(missing_items)
        
        for row in website_data:
            new_entry = {
                "brand": row[0],
                "name": row[1],
                "score": calculate_score(rubric_data[f"{row[0]} {row[1]}"]),
                "missing rubrics": missing_rubric(rubric_data[f"{row[0]} {row[1]}"])
             }
            data.append(new_entry)

    with open("client_review.json", mode="w") as file:
        json.dump(data, file, indent=4)

    print("Review packaged for client.")





# assess_products()

to_database()

to_client()

   