# Outfit Recommender V2
import os 
os.system('cls')

# Welcomes the user.
print("Welcome to the Outfit Recommender App!")
print("This is a program designed to help students find apropriate clothes for shops in Worcester Technical High School.")
print("Let's get started!\n")

# shoplist is just a list of all the shops in the school, it is only used to print all the shops.
shopslist = [
    "Programming and Web Development", "HVAC", "Plumbing", "Allied Health", "Veterinary Assistant",
    "Advanced Manufacturing", "Culinary Arts", "Hospitality and Hotel Management",
    "Finance and Marketing", "Environmental", "Computer Aided Drafting (CAD)", "ISSN", "Robotics",
    "Auto Tech", "Auto Collision", "Early Childhood", "Carpentry", "Graphics",
    "Painting and Design", "Welding", "Cosmetology"
]

# Dictionary of all shops and all the uniforms in the school
shops = {
    "webdev": "Jeans and a polo with a collar/shop t-shirt with closed toe shoes.",
    "hvac": "Hard sole work boots, blue or black work pants, clear safety glasses, black sweatshirt or black/maroon t-shirt with program logo, pants secured above waist with a belt.",
    "advancedmanufacturing": "Hard-sole work boots/work shoes, dark work pants or jeans, T-shirt with Advanced Manufacturing logo. No shorts, skirts, crocs, loose clothing, hoods, or jewelry. Safety glasses required. Long hair MUST be tied back.",
    "autotech": "Hard-sole work boots, dark blue work pants, dark blue Automotive Technology t-shirt or sweatshirt, and clear safety glasses.",
    "cad": "No open-toed shoes, dark blue slacks/skirts, and a palace blue polo with logo.",
    "robotics": "Black or tan work pants, black jeans, black T-shirt with logo. No open-toed shoes, slippers, or shoes with holes allowed. No sweatpants, hoods, hats, or bonnets.",
    "welding": "Hard sole work boots, dark work pants, dark long sleeves work shirt with logo, and safety glasses.",
    "alliedhealth": "Ceil blue scrubs and jacket. Optional white long-sleeve undershirt. White closed-toe, wipeable shoes. No crocs. No jewelry except watches. No fake nails.",
    "biotech": "Gray scrub pants and top or t-shirt. Closed-toed shoes, lab coat, and safety glasses.",
    "vetassistant": "Royal blue scrubs (grades 9-11), maroon (grade 12). Hard sole closed-toed shoes, black/gray sweatshirt allowed. No fake nails.",
    "cosmetology": "Black or white closed shoes, black pants and top, and black smock.",
    "earlychildhood": "Black scrub pants, shop sweatshirt or polo, no hoods/hats/bonnets, no open-toed shoes.",
    "carpentry": "Hard sole work boots, tan carpenter pants, WTHS carpentry shirt, clear safety glasses, cut-resistant gloves. No hoodies/jewelry. Hair tied back.",
    "electrical": "Safety toe leather boots, blue jeans, gray T-shirt with logo, safety glasses. Sweatshirt must be gray with shop logo or plain.",
    "paintingdesign": "White painter's pants, hard-soled oil-resistant boots, painting shirt or sweatshirt, safety glasses.",
    "plumbing": "Hard-sole work shoes, dark blue pants with belt, dark blue plumbing shirt or sweatshirt, and safety glasses.",
    "culinary": "Black non-slip shoes, checked uniform pants, white cook's shirt or jacket, white T-shirt, apron, and chef's hat. No jewelry or facial hair.",
    "finance": "Beige/black slacks or skirt and polo with shop logo. Shop sweatshirts/jackets allowed. No sweatpants or hoods.",
    "hotel": "Solid black closed-toe shoes, black dress pants or skirt, apron, black bow tie, shop logo shirt and jacket. No shorts/fake nails.",
    "issn": "Black/gray/white/blue polo with ISSN logo. Shop-approved outerwear. No ripped pants, hats, or open-toed shoes.",
    "graphics": "Closed-toed shoes, black work pants, charcoal gray shirt or polo with Graphics logo.",
    "autocollision": "Hard-sole work boots, dark gray pants, light gray Auto Collision shirt or sweatshirt, safety glasses.",
    "environmental": "Shop logo shirt, jeans (no holes), hiking boots, waders, no jewelry or leggings. Safety required."
}

# Aliases map for user input to internal shop keys
aliases = {
    # WEB DEV
    "programming": "webdev",
    "webdev": "webdev",
    "webdevelopment": "webdev",

    # HVAC
    "hvac": "hvac",
    "heating": "hvac",
    "ventilation": "hvac",
    "airconditioning": "hvac",
    "heatingventilationandairconditioning": "hvac",

    # ADVANCED
    "advancedmanufacturing": "advancedmanufacturing",
    "advanced": "advancedmanufacturing",

    # AUTOTECH
    "autotech": "autotech",
    "autotechnology": "autotech",
    "automotivetechnology": "autotech",

    # CAD
    "cad": "cad",
    "computeraideddrafting": "cad",

    # ROBOTICS
    "robotics": "robotics",
    "roboticsandautomation": "robotics",

    # WELDING
    "welding": "welding",

    # ALLIED
    "alliedhealth": "alliedhealth",
    "health": "alliedhealth",

    # BIO
    "biotech": "biotech",
    "biotechnology": "biotech",

    # VET
    "vet": "vetassistant",
    "veterinaryassistant": "vetassistant",

    # COSMO
    "cosmetology": "cosmetology",
    "cosmo": "cosmetology",

    # EARLY CHILDHOOD
    "earlychildhood": "earlychildhood",
    "childhood": "earlychildhood",

    # CARPENTRY
    "carpentry": "carpentry",
    "carpenter": "carpentry",

    # ELECTRICAL
    "electrical": "electrical",
    "electricity": "electrical",

    # PND
    "pnd": "paintingdesign",
    "painting": "paintingdesign",
    "paintinganddesign": "paintingdesign",

    # PLUMBING
    "plumbing": "plumbing",

    # CULINARY
    "culinary": "culinary",
    "culinaryarts": "culinary",

    # FINANCE
    "finance": "finance",
    "marketing": "finance",
    "business": "finance",
    "financeandmarketing": "finance",

    # HOSPITALITY
    "hotel": "hotel",
    "hospitality": "hotel",
    "hotelmanagement": "hotel",

    # ISSN
    "issn": "issn",
    "networking": "issn",

    # GRAPHICS
    "graphics": "graphics",
    "graphicdesign": "graphics",

    # AUTOCOLLISION
    "autocollision": "autocollision",
    "collision": "autocollision",
    "autobody": "autocollision",

    # ENVIRONMENTAL
    "environmental": "environmental",
}

# while loop, main algorithm
while True:
    # shows the shops in the school (printed out)
    showlist = input("Would you like to see a list of all the shops in the school? (yes/no): \n>").strip().lower()
    if showlist == "yes":
        print("\nThe shops are:\n")
        for shop in shopslist:
            # makes it in a straight line, bulleted.
            print(f"• {shop}")
        print()

    elif showlist == "no":
        print("\nOkay, let's continue!\n")

    else:
        print("\nInvalid input. Please type 'yes' or 'no'.\n")
        # repeats the loop from the top.
        continue

    # finding the shop in the main dictionary.
    shopinput = input("Enter the shop name you're looking for:\n> ").strip().lower().replace(" ", "").replace(",", "").replace("-", "")  # replace is a "better" strip (i dont need it it was just to test)

    # the "get" finds the aliases the shop is from the shop input and assigns it to shop key.
    shopkey = aliases.get(shopinput)

    # this code checks if the aliases in the shop input is in the aliases dictionary and if it is, it prints out the shops and if not,
    # it runs the error and the whole while loop restarts 

    if shopkey and shopkey in shops:
        print("\nThe Shop uniform for this shop is:")
        print(shops[shopkey])

    else:  # This is the error code (need to make more aliases for all the shops.)
        print("This shop was not found. Check your spelling and try again or try a different name for this shop.\n")
        continue

    # This code asks if the user wants to check another shop's uniform, if yes, the loop restarts and if no, the loop ends and the program ends.
    repeat = input("\nWould you like to check another shop? (yes/no): \n>").strip().lower()
    if repeat == "yes":
        continue
    elif repeat == "no":
        print("\nThank you for using the Outfit Recommender App! Have a great day!")
        break
    else:
        # if there is a typo in the repeat, the code still ends.(bug)
        print("Invalid input. Exiting the program.")
        break
    


