import json

print("50+ real government schemes ka data bana raha hoon...")

schemes = [
    # ===== AGRICULTURE =====
    {
        "id": "pm-kisan",
        "name": "PM Kisan Samman Nidhi",
        "ministry": "Agriculture",
        "category": "Agriculture",
        "state": "all",
        "eligibility": {"occupation": ["farmer"], "min_age": 18, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Rs 6000 per year in 3 installments of Rs 2000 each directly to bank account",
        "documents": ["Aadhaar card", "Bank passbook", "Land records"],
        "apply_url": "https://pmkisan.gov.in",
        "searchable_text": "PM Kisan Samman Nidhi financial support for farmers agriculture Rs 6000 per year small marginal farmers land owner"
    },
    {
        "id": "kisan-credit-card",
        "name": "Kisan Credit Card",
        "ministry": "Agriculture",
        "category": "Agriculture",
        "state": "all",
        "eligibility": {"occupation": ["farmer", "fisherman", "animal husbandry"], "min_age": 18, "max_age": 75, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Short term credit up to Rs 3 lakh at 4% interest rate for farming needs seeds fertilizers",
        "documents": ["Aadhaar card", "Land records", "Passport photo"],
        "apply_url": "https://www.nabard.org",
        "searchable_text": "Kisan Credit Card loan credit farmers agriculture seeds fertilizer equipment low interest rate 4 percent"
    },
    {
        "id": "pm-fasal-bima",
        "name": "PM Fasal Bima Yojana",
        "ministry": "Agriculture",
        "category": "Agriculture",
        "state": "all",
        "eligibility": {"occupation": ["farmer"], "min_age": 18, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Crop insurance against natural calamities flood drought at very low premium 2% for kharif",
        "documents": ["Aadhaar card", "Land records", "Bank passbook", "Sowing certificate"],
        "apply_url": "https://pmfby.gov.in",
        "searchable_text": "PM Fasal Bima crop insurance farmers flood drought natural disaster protection kharif rabi premium subsidy"
    },
    {
        "id": "soil-health-card",
        "name": "Soil Health Card Scheme",
        "ministry": "Agriculture",
        "category": "Agriculture",
        "state": "all",
        "eligibility": {"occupation": ["farmer"], "min_age": 18, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Free soil testing and health card with fertilizer recommendations to improve crop yield",
        "documents": ["Aadhaar card", "Land records"],
        "apply_url": "https://soilhealth.dac.gov.in",
        "searchable_text": "Soil health card free soil testing fertilizer recommendations farmers crop yield improvement agriculture"
    },
    {
        "id": "pradhan-mantri-krishi",
        "name": "PM Krishi Sinchai Yojana",
        "ministry": "Agriculture",
        "category": "Agriculture",
        "state": "all",
        "eligibility": {"occupation": ["farmer"], "min_age": 18, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Subsidy on drip and sprinkler irrigation equipment up to 55% for small farmers",
        "documents": ["Aadhaar card", "Land records", "Bank passbook"],
        "apply_url": "https://pmksy.gov.in",
        "searchable_text": "PM Krishi Sinchai irrigation drip sprinkler water farmers subsidy agriculture water conservation"
    },
    {
        "id": "e-nam",
        "name": "e-NAM Portal",
        "ministry": "Agriculture",
        "category": "Agriculture",
        "state": "all",
        "eligibility": {"occupation": ["farmer"], "min_age": 18, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Online trading platform to sell crops directly at best price without middlemen",
        "documents": ["Aadhaar card", "Bank passbook", "Mobile number"],
        "apply_url": "https://enam.gov.in",
        "searchable_text": "e-NAM online trading platform farmers sell crops best price mandi agriculture direct market"
    },

    # ===== EDUCATION =====
    {
        "id": "pm-scholarship",
        "name": "PM Scholarship Scheme",
        "ministry": "Education",
        "category": "Education",
        "state": "all",
        "eligibility": {"occupation": ["student"], "min_age": 17, "max_age": 25, "income_max": 600000, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Rs 2500 per month for boys and Rs 3000 per month for girls for professional courses",
        "documents": ["Aadhaar card", "Mark sheets", "Income certificate", "Bank account"],
        "apply_url": "https://scholarships.gov.in",
        "searchable_text": "PM Scholarship monthly stipend students higher education engineering medical professional courses boys girls"
    },
    {
        "id": "nsp-scholarship",
        "name": "National Scholarship Portal",
        "ministry": "Education",
        "category": "Education",
        "state": "all",
        "eligibility": {"occupation": ["student"], "min_age": 10, "max_age": 30, "income_max": 250000, "category": ["sc", "st", "obc", "minority"]},
        "benefits": "Various scholarships from Rs 1000 to Rs 20000 per year for pre and post matric students",
        "documents": ["Aadhaar card", "Mark sheets", "Income certificate", "Caste certificate"],
        "apply_url": "https://scholarships.gov.in",
        "searchable_text": "National Scholarship Portal NSP SC ST OBC minority students pre matric post matric education financial help"
    },
    {
        "id": "mid-day-meal",
        "name": "PM POSHAN Scheme",
        "ministry": "Education",
        "category": "Education",
        "state": "all",
        "eligibility": {"occupation": ["student"], "min_age": 6, "max_age": 14, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Free cooked nutritious meal daily for school children in government schools",
        "documents": ["School enrollment proof"],
        "apply_url": "https://pmposhan.education.gov.in",
        "searchable_text": "PM POSHAN mid day meal free food school children nutrition government school primary education"
    },
    {
        "id": "samagra-shiksha",
        "name": "Samagra Shiksha Abhiyan",
        "ministry": "Education",
        "category": "Education",
        "state": "all",
        "eligibility": {"occupation": ["student"], "min_age": 6, "max_age": 18, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Free textbooks uniforms school infrastructure improvement for government school students",
        "documents": ["School enrollment", "Aadhaar card"],
        "apply_url": "https://samagrashiksha.in",
        "searchable_text": "Samagra Shiksha free textbooks uniforms school students education infrastructure government schools"
    },
    {
        "id": "vidya-lakshmi",
        "name": "Vidya Lakshmi Education Loan",
        "ministry": "Finance",
        "category": "Education",
        "state": "all",
        "eligibility": {"occupation": ["student"], "min_age": 16, "max_age": 35, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Education loan up to Rs 6.5 lakh without collateral at subsidized interest rate",
        "documents": ["Aadhaar card", "Admission letter", "Mark sheets", "Income certificate"],
        "apply_url": "https://www.vidyalakshmi.co.in",
        "searchable_text": "Vidya Lakshmi education loan students college university higher education without collateral interest subsidy"
    },
    {
        "id": "eklavya-school",
        "name": "Eklavya Model Residential School",
        "ministry": "Tribal Affairs",
        "category": "Education",
        "state": "all",
        "eligibility": {"occupation": ["student"], "min_age": 10, "max_age": 18, "income_max": None, "category": ["st"]},
        "benefits": "Free residential schooling with food lodging and education for tribal students class 6 to 12",
        "documents": ["Aadhaar card", "Caste certificate", "Birth certificate"],
        "apply_url": "https://tribal.nic.in",
        "searchable_text": "Eklavya Model Residential School tribal ST students free boarding lodging education class 6 to 12"
    },

    # ===== HEALTH =====
    {
        "id": "ayushman-bharat",
        "name": "Ayushman Bharat PM-JAY",
        "ministry": "Health",
        "category": "Health",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 100, "income_max": 500000, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Health insurance Rs 5 lakh per family per year for hospitalization treatment at empanelled hospitals",
        "documents": ["Aadhaar card", "Ration card", "Income certificate"],
        "apply_url": "https://pmjay.gov.in",
        "searchable_text": "Ayushman Bharat health insurance Rs 5 lakh hospitalization poor families medical treatment free hospital"
    },
    {
        "id": "janani-suraksha",
        "name": "Janani Suraksha Yojana",
        "ministry": "Health",
        "category": "Health",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 14, "max_age": 45, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Cash assistance Rs 1400 in rural and Rs 1000 in urban areas for pregnant women for institutional delivery",
        "documents": ["Aadhaar card", "MCH card", "Bank account"],
        "apply_url": "https://nhm.gov.in",
        "searchable_text": "Janani Suraksha Yojana pregnant women cash assistance delivery hospital maternity safe motherhood"
    },
    {
        "id": "mission-indradhanush",
        "name": "Mission Indradhanush",
        "ministry": "Health",
        "category": "Health",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 5, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Free immunization vaccination for children against 12 diseases including polio measles TB hepatitis",
        "documents": ["Birth certificate", "Aadhaar card"],
        "apply_url": "https://nhm.gov.in",
        "searchable_text": "Mission Indradhanush free vaccination immunization children polio measles TB hepatitis diseases prevention"
    },
    {
        "id": "pm-swasthya",
        "name": "PM National Dialysis Programme",
        "ministry": "Health",
        "category": "Health",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Free dialysis services for poor patients with kidney disease at district hospitals",
        "documents": ["Aadhaar card", "BPL card", "Medical prescription"],
        "apply_url": "https://nhm.gov.in",
        "searchable_text": "PM Dialysis Programme free kidney disease treatment dialysis poor patients district hospital health"
    },
    {
        "id": "rashtriya-arogya-nidhi",
        "name": "Rashtriya Arogya Nidhi",
        "ministry": "Health",
        "category": "Health",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Financial assistance up to Rs 15 lakh for life threatening diseases treatment at government hospitals",
        "documents": ["Aadhaar card", "BPL certificate", "Medical reports"],
        "apply_url": "https://mohfw.gov.in",
        "searchable_text": "Rashtriya Arogya Nidhi financial assistance life threatening diseases cancer heart treatment government hospital"
    },

    # ===== HOUSING =====
    {
        "id": "pm-awas-urban",
        "name": "PM Awas Yojana Urban",
        "ministry": "Housing",
        "category": "Housing",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 100, "income_max": 1800000, "category": ["general", "sc", "st", "obc", "ews", "lig"]},
        "benefits": "Subsidy on home loan interest up to Rs 2.67 lakh for buying or constructing house in urban areas",
        "documents": ["Aadhaar card", "Income certificate", "Bank account", "Property documents"],
        "apply_url": "https://pmaymis.gov.in",
        "searchable_text": "PM Awas Yojana Urban affordable housing subsidy home loan urban poor EWS LIG house construction"
    },
    {
        "id": "pm-awas-gramin",
        "name": "PM Awas Yojana Gramin",
        "ministry": "Rural Development",
        "category": "Housing",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Rs 1.20 lakh in plains and Rs 1.30 lakh in hilly areas for rural poor to construct pucca house",
        "documents": ["Aadhaar card", "BPL card", "Bank account", "SECC data"],
        "apply_url": "https://pmayg.nic.in",
        "searchable_text": "PM Awas Yojana Gramin rural house construction poor BPL pucca housing financial assistance"
    },
    {
        "id": "rajiv-awas",
        "name": "Rajiv Awas Yojana",
        "ministry": "Housing",
        "category": "Housing",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 100, "income_max": 500000, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Affordable housing for slum dwellers with basic amenities water sanitation electricity",
        "documents": ["Aadhaar card", "Income certificate", "Residence proof"],
        "apply_url": "https://mhupa.gov.in",
        "searchable_text": "Rajiv Awas Yojana slum housing affordable basic amenities water sanitation electricity poor urban"
    },

    # ===== WOMEN =====
    {
        "id": "sukanya-samriddhi",
        "name": "Sukanya Samriddhi Yojana",
        "ministry": "Women and Child Development",
        "category": "Women",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 10, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "High interest savings scheme 8.2% for girl child education and marriage expenses",
        "documents": ["Girl child birth certificate", "Parent Aadhaar", "Bank account"],
        "apply_url": "https://www.indiapost.gov.in",
        "searchable_text": "Sukanya Samriddhi Yojana girl child savings high interest education marriage beti bachao"
    },
    {
        "id": "beti-bachao-beti-padhao",
        "name": "Beti Bachao Beti Padhao",
        "ministry": "Women and Child Development",
        "category": "Women",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 18, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Support for girl child welfare education awareness programs financial incentives",
        "documents": ["Birth certificate", "Parent Aadhaar"],
        "apply_url": "https://wcd.nic.in",
        "searchable_text": "Beti Bachao Beti Padhao girl child education welfare awareness female empowerment"
    },
    {
        "id": "pm-matru-vandana",
        "name": "Pradhan Mantri Matru Vandana Yojana",
        "ministry": "Women and Child Development",
        "category": "Women",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 45, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Rs 5000 maternity benefit in 3 installments for first live birth to pregnant lactating women",
        "documents": ["Aadhaar card", "MCH card", "Bank account", "Pregnancy registration"],
        "apply_url": "https://pmmvy.wcd.gov.in",
        "searchable_text": "PM Matru Vandana maternity benefit pregnant women Rs 5000 first child lactating mother health nutrition"
    },
    {
        "id": "mahila-shakti-kendra",
        "name": "Mahila Shakti Kendra",
        "ministry": "Women and Child Development",
        "category": "Women",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 60, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Skill development training livelihood support and awareness for rural women empowerment",
        "documents": ["Aadhaar card", "Address proof"],
        "apply_url": "https://wcd.nic.in",
        "searchable_text": "Mahila Shakti Kendra women empowerment skill development training livelihood rural women awareness"
    },
    {
        "id": "ujjwala-yojana",
        "name": "PM Ujjwala Yojana",
        "ministry": "Petroleum",
        "category": "Women",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 100, "income_max": 200000, "category": ["sc", "st", "obc", "ews"]},
        "benefits": "Free LPG gas connection with first cylinder and stove to BPL women for clean cooking fuel",
        "documents": ["Aadhaar card", "BPL ration card", "Bank account"],
        "apply_url": "https://www.pmuy.gov.in",
        "searchable_text": "PM Ujjwala Yojana free LPG gas connection poor women BPL clean cooking fuel cylinder stove"
    },
    {
        "id": "mp-ladli-laxmi",
        "name": "Ladli Laxmi Yojana",
        "ministry": "Women and Child Development",
        "category": "Women",
        "state": "Madhya Pradesh",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 1, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Rs 1.43 lakh total financial support for girl child education and marriage in MP",
        "documents": ["Girl birth certificate", "Parent Aadhaar", "MP residence proof"],
        "apply_url": "https://ladlilaxmi.mp.gov.in",
        "searchable_text": "Ladli Laxmi Yojana Madhya Pradesh girl child education marriage financial support MP state scheme"
    },
    {
        "id": "one-stop-centre",
        "name": "One Stop Centre Sakhi",
        "ministry": "Women and Child Development",
        "category": "Women",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Integrated support for women affected by violence including shelter medical legal police help",
        "documents": ["Any ID proof"],
        "apply_url": "https://wcd.nic.in",
        "searchable_text": "One Stop Centre Sakhi women violence shelter medical legal police support protection safety"
    },

    # ===== BUSINESS / ROZGAR =====
    {
        "id": "pm-mudra",
        "name": "PM MUDRA Yojana",
        "ministry": "Finance",
        "category": "Business",
        "state": "all",
        "eligibility": {"occupation": ["small business", "entrepreneur", "self employed"], "min_age": 18, "max_age": 65, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Business loan up to Rs 10 lakh without collateral — Shishu 50k Kishore 5L Tarun 10L",
        "documents": ["Aadhaar card", "Business plan", "Bank statement", "Address proof"],
        "apply_url": "https://mudra.org.in",
        "searchable_text": "PM MUDRA loan small business entrepreneur self employed Rs 10 lakh without collateral Shishu Kishore Tarun"
    },
    {
        "id": "startup-india",
        "name": "Startup India Initiative",
        "ministry": "Commerce",
        "category": "Business",
        "state": "all",
        "eligibility": {"occupation": ["entrepreneur", "small business"], "min_age": 18, "max_age": 60, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Tax exemption for 3 years funding support Rs 10000 crore fund mentorship network for startups",
        "documents": ["Aadhaar card", "Business registration", "PAN card"],
        "apply_url": "https://www.startupindia.gov.in",
        "searchable_text": "Startup India new business tax exemption funding support mentorship entrepreneur innovation technology"
    },
    {
        "id": "pmegp",
        "name": "PM Employment Generation Programme",
        "ministry": "MSME",
        "category": "Business",
        "state": "all",
        "eligibility": {"occupation": ["entrepreneur", "self employed", "any"], "min_age": 18, "max_age": 55, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Subsidy 15-35% on project cost up to Rs 25 lakh for manufacturing Rs 10 lakh for service sector",
        "documents": ["Aadhaar card", "Educational qualification", "Project report", "Bank account"],
        "apply_url": "https://kviconline.gov.in",
        "searchable_text": "PMEGP employment generation subsidy manufacturing service sector small business new enterprise loan"
    },
    {
        "id": "stand-up-india",
        "name": "Stand Up India",
        "ministry": "Finance",
        "category": "Business",
        "state": "all",
        "eligibility": {"occupation": ["entrepreneur", "small business"], "min_age": 18, "max_age": 65, "income_max": None, "category": ["sc", "st"]},
        "benefits": "Bank loan Rs 10 lakh to Rs 1 crore for SC ST and women entrepreneurs for new enterprise",
        "documents": ["Aadhaar card", "Caste certificate", "Business plan", "Bank account"],
        "apply_url": "https://www.standupmitra.in",
        "searchable_text": "Stand Up India SC ST women entrepreneur loan Rs 1 crore new business enterprise manufacturing service"
    },
    {
        "id": "skill-india",
        "name": "Skill India Mission",
        "ministry": "Skill Development",
        "category": "Business",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 15, "max_age": 45, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Free skill training certification and job placement support in 40+ sectors including IT construction",
        "documents": ["Aadhaar card", "Educational certificate", "Passport photo"],
        "apply_url": "https://www.skillindia.gov.in",
        "searchable_text": "Skill India free training certification job placement youth vocational IT construction hospitality employment"
    },
    {
        "id": "mnrega",
        "name": "Mahatma Gandhi NREGA",
        "ministry": "Rural Development",
        "category": "Business",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "100 days guaranteed wage employment per year at minimum wage Rs 220-300 per day for rural households",
        "documents": ["Aadhaar card", "Job card", "Bank account"],
        "apply_url": "https://nrega.nic.in",
        "searchable_text": "MNREGA NREGA 100 days employment guarantee rural households wage work minimum wage job card"
    },

    # ===== SOCIAL WELFARE =====
    {
        "id": "jan-dhan",
        "name": "PM Jan Dhan Yojana",
        "ministry": "Finance",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 10, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Zero balance bank account with Rs 10000 overdraft Rs 2 lakh accident insurance free RuPay debit card",
        "documents": ["Aadhaar card", "Passport photo"],
        "apply_url": "https://pmjdy.gov.in",
        "searchable_text": "PM Jan Dhan zero balance bank account overdraft accident insurance RuPay debit card unbanked poor"
    },
    {
        "id": "national-pension",
        "name": "National Pension System",
        "ministry": "Finance",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 70, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Pension after retirement with government contribution matching up to Rs 1000 per year tax benefits",
        "documents": ["Aadhaar card", "PAN card", "Bank account"],
        "apply_url": "https://www.npscra.nsdl.co.in",
        "searchable_text": "National Pension System retirement pension old age savings tax benefit government contribution NPS"
    },
    {
        "id": "pm-jeevan-jyoti",
        "name": "PM Jeevan Jyoti Bima Yojana",
        "ministry": "Finance",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 50, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Life insurance coverage Rs 2 lakh at only Rs 436 per year renewable term life insurance",
        "documents": ["Aadhaar card", "Bank account"],
        "apply_url": "https://financialservices.gov.in",
        "searchable_text": "PM Jeevan Jyoti life insurance Rs 2 lakh low premium Rs 436 per year term life coverage poor"
    },
    {
        "id": "pm-suraksha-bima",
        "name": "PM Suraksha Bima Yojana",
        "ministry": "Finance",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 70, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Accident insurance Rs 2 lakh death Rs 1 lakh partial disability at only Rs 20 per year",
        "documents": ["Aadhaar card", "Bank account"],
        "apply_url": "https://financialservices.gov.in",
        "searchable_text": "PM Suraksha Bima accident insurance Rs 2 lakh death disability cheap premium Rs 20 per year poor"
    },
    {
        "id": "atal-pension",
        "name": "Atal Pension Yojana",
        "ministry": "Finance",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 18, "max_age": 40, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Guaranteed pension Rs 1000 to Rs 5000 per month after age 60 based on contribution amount",
        "documents": ["Aadhaar card", "Bank account", "Mobile number"],
        "apply_url": "https://npscra.nsdl.co.in",
        "searchable_text": "Atal Pension Yojana guaranteed pension old age Rs 5000 monthly retirement unorganized sector workers"
    },
    {
        "id": "indira-gandhi-pension",
        "name": "Indira Gandhi National Old Age Pension",
        "ministry": "Rural Development",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 60, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Monthly pension Rs 200 for age 60-79 and Rs 500 for age 80 and above for BPL elderly",
        "documents": ["Aadhaar card", "Age proof", "BPL card", "Bank account"],
        "apply_url": "https://nsap.nic.in",
        "searchable_text": "Indira Gandhi Old Age Pension elderly senior citizen BPL monthly pension Rs 500 retirement social security"
    },
    {
        "id": "pm-garib-kalyan",
        "name": "PM Garib Kalyan Anna Yojana",
        "ministry": "Food",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 0, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "5 kg free food grain wheat rice per person per month for poor families under NFSA",
        "documents": ["Aadhaar card", "Ration card"],
        "apply_url": "https://dfpd.gov.in",
        "searchable_text": "PM Garib Kalyan Anna Yojana free food grain wheat rice poor families ration card NFSA monthly"
    },
    {
        "id": "disability-scholarship",
        "name": "Scholarship for Disabled Students",
        "ministry": "Social Justice",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["student"], "min_age": 5, "max_age": 25, "income_max": 250000, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Scholarship Rs 500 to Rs 2000 per month for students with disability for education support",
        "documents": ["Aadhaar card", "Disability certificate", "Mark sheets", "Income certificate"],
        "apply_url": "https://scholarships.gov.in",
        "searchable_text": "Scholarship disabled students disability certificate education financial support monthly stipend"
    },
    {
        "id": "pm-vishwakarma",
        "name": "PM Vishwakarma Yojana",
        "ministry": "MSME",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["artisan", "craftsman", "self employed"], "min_age": 18, "max_age": 70, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Rs 15000 toolkit support training Rs 1 lakh loan at 5% interest for traditional artisans craftsmen",
        "documents": ["Aadhaar card", "Bank account", "Mobile number"],
        "apply_url": "https://pmvishwakarma.gov.in",
        "searchable_text": "PM Vishwakarma artisan craftsman carpenter blacksmith potter weaver toolkit loan training support"
    },
    {
        "id": "digital-india",
        "name": "Digital India Programme",
        "ministry": "IT",
        "category": "Social Welfare",
        "state": "all",
        "eligibility": {"occupation": ["any"], "min_age": 10, "max_age": 100, "income_max": None, "category": ["general", "sc", "st", "obc"]},
        "benefits": "Free digital literacy training internet access common service centres for all citizens",
        "documents": ["Aadhaar card"],
        "apply_url": "https://digitalindia.gov.in",
        "searchable_text": "Digital India free internet digital literacy training common service centre CSC technology access"
    }
]

with open("raw_schemes.json", "w", encoding="utf-8") as f:
    json.dump(schemes, f, ensure_ascii=False, indent=2)

print(f"\nTotal {len(schemes)} schemes save ho gayi!")
print("\nCategory wise breakdown:")
from collections import Counter
cats = Counter(s['category'] for s in schemes)
for cat, count in cats.items():
    print(f"  {cat}: {count} schemes")

print("\nFile bani: raw_schemes.json")
print("Ab build_index.py chalao!")
