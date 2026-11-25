from type_annotations import Categories

TRANSACTION_DESCIPTION_TO_CATEGORY: dict[str, Categories] = {
    # Comics
    'COOL KIDS COMICS': Categories.Comics,
    # Groceries
    'Costco': Categories.Groceries,
    'STEWLEONARD': Categories.Groceries,
    'SQ *THE BAGEL PLACE': Categories.Groceries,
    #Miscellaneous
    'Amazon': Categories.Miscellaneous,
    'COSTCO *ANNUAL RENEWAL': Categories.Miscellaneous,
    'NEW YORK STATE DMV': Categories.Miscellaneous,
    'ANNUAL MEMBERSHIP FEE': Categories.Miscellaneous,
    
    #Insurance
    'USAA': Categories.Insurance,

    #Subscriptions
    'AAA MEMBERSHIP DUES': Categories.Subscriptions,
    'CrunchyRoll':  Categories.Subscriptions,
    'Obsidian': Categories.Subscriptions,
    'Apple': Categories.Subscriptions,
    'Spotify': Categories.Subscriptions,
    'COSTCO *Annual Renewal': Categories.Subscriptions,
    'METROPOLITAN DENTAL ARTS': Categories.Subscriptions,
    'LA FITNESS': Categories.Subscriptions,

    # Guilt Free
    'Teng and Sons': Categories.GuiltFree,

    # Transportation
    'Shell OIL': Categories.Transportation,
    'MTA*LIRR ETIX TICKET': Categories.Transportation,
    'E-Z*PASSNY REBILL': Categories.Transportation,
    'NYCDOT PARKNYC': Categories.Transportation,
    'Petroleum': Categories.Transportation,
    'ULTRA FUEL':  Categories.Transportation,
    'EXXON ALL AMERICAN MOT': Categories.Transportation,
    
    #Therapy
    'SOUTH SHORE COUNSELING': Categories.Therapy,
    #Phone
    'TMOBILE': Categories.Phone
}

TRANSACTIONS_TO_IGNORE = [
    "PAYMENT THANK YOU"
]