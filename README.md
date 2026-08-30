# LifeHack 2026: Project Rezolve Catalyst

Traditional e-commerce relies on keywords, ads, and product catalogs designed for human shoppers. However, consumers are increasingly using AI assistants and shopping agents to find products based on their specific needs.

Instead of searching for “running shoes size 10,” a customer might ask:


>“I’m training for a half marathon in Singapore’s humid weather and need lightweight shoes under S$200.”
>

For AI assistants such as Rezolve AI to make accurate recommendations, product descriptions need to provide clear, structured, and contextual information.

However, many online retailers still use descriptions designed mainly for websites and SEO. This can make it difficult for AI to understand, compare, and recommend the most suitable products.

Our project addresses this problem by analysing existing product descriptions and identifying areas for improvement. Using our own AI model, we generate AI-friendly product descriptions that provide clearer product information and context.

The goal is to help retailers make their products easier for AI agents to understand, compare, and ultimately recommend to the right customers.

Currently we have coded our project to analyse shoes on Vogacloset, but we are able to modify the rubics for other products such as laptops on other websites.

# How It Works

Our system follows a simple pipeline:

Retailer Website → Product Scraper → products.csv → AI Analysis → AI-Friendliness Score

    Procedure:

        1. Run "website_scraper.py"
        2. Run "main.py" [access_products() function]
        3. Run "main.py" [to_database() and to_client() functions]
        4. Retailer to review "client_review.json" file and update product description according to recommendations


### 1. Scrape Product Information

Our system scrapes product information from a retailer's website and stores the results in "product_database.csv".

The CSV contains:

    Brand Name
    Product Name
    Price
    Description
    URL
### 2. Analyse Product Descriptions

The description of each product is passed to "main.py" [access_products() function], which sends the description to our AI model for analysis.

The model evaluates the description against a predefined set of variables required for an AI-friendly product description. This returns "product_rubrics.json" which contains all information passed back from the AI


### 3. Calculate the AI-Friendliness Score

We then run "main.py" [to_database() and to_client() functions].

The to_database() function returns the "AI_database.json" file which then can be accessed by Rezolve AI to read through the details of each product analysed. The file contains the followiing:

    (For each product)
    "brand":
    "name":
    "price":
    "rubrics":


The to_client() returns a seperate "client_review.json" file which contains the following:

    (For each product)
    "brand":
    "name":
    "score":
    "missing rubrics":
 
The model counts how many required variables are satisfied and compares this against the total number of variables. 

For example, if there are 15 variables, a product description could receive a score out of 15.

0–5 / 15	❌ Unsatisfactory — significant information is missing. If any mandatory variable is missing, the description must be revised.

6–10 / 15	⚠️ Needs Improvement — some important variables are still missing.

11–15 / 15	✅ AI-Friendly — the description satisfies most of the required variables.

The variables that are missing are listed under "missing_rubrics", allowing the retailer to modify their description once more.

# Copyright

Made by team: LH26-QGRYQX (Zen, Timothy, Cayden)

Problem Statement Catagory: Consumerism


 

