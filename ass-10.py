# 1. Create labelled corpus

data = [

    # SYMPTOMS
    ("What are the symptoms of diabetes?", "symptoms"),
    ("How can I identify diabetes?", "symptoms"),
    ("Why do diabetic patients feel thirsty?", "symptoms"),
    ("Does diabetes cause frequent urination?", "symptoms"),
    ("Can blurred vision be a sign of diabetes?", "symptoms"),
    ("What are the early warning signs of diabetes?", "symptoms"),

    # CAUSES AND RISK FACTORS
    ("What causes diabetes?", "causes_risk"),
    ("Is diabetes hereditary?", "causes_risk"),
    ("Does obesity increase diabetes risk?", "causes_risk"),
    ("Can family history cause diabetes?", "causes_risk"),
    ("Who is at higher risk of developing diabetes?", "causes_risk"),
    ("Does age affect the risk of type 2 diabetes?", "causes_risk"),

    # DIET
    ("What foods should diabetic patients eat?", "diet"),
    ("Is brown rice suitable for diabetics?", "diet"),
    ("Which fruits are good for diabetes?", "diet"),
    ("Should people with diabetes avoid sugary drinks?", "diet"),
    ("What is a healthy diet for diabetes?", "diet"),
    ("Can diabetic patients eat carbohydrates?", "diet"),

    # EXERCISE
    ("How does exercise help control blood sugar?", "exercise"),
    ("What exercises are suitable for diabetics?", "exercise"),
    ("Is walking beneficial for diabetes?", "exercise"),
    ("How often should diabetic patients exercise?", "exercise"),
    ("Can physical activity improve insulin sensitivity?", "exercise"),
    ("Does cycling help manage diabetes?", "exercise"),

    # MEDICATION
    ("What medicines are used to treat diabetes?", "medication"),
    ("What is insulin used for?", "medication"),
    ("How does metformin work?", "medication"),
    ("Are insulin injections necessary for all diabetics?", "medication"),
    ("What are common diabetes medications?", "medication"),
    ("Can diabetes be managed with medication?", "medication"),

    # MONITORING
    ("How can I check my blood sugar level?", "monitoring"),
    ("What is a glucometer?", "monitoring"),
    ("How often should blood sugar be checked?", "monitoring"),
    ("What is continuous glucose monitoring?", "monitoring"),
    ("Why is regular glucose monitoring important?", "monitoring"),
    ("When should I measure my blood sugar?", "monitoring"),

    # PREVENTION
    ("How can type 2 diabetes be prevented?", "prevention"),
    ("Can a healthy lifestyle reduce diabetes risk?", "prevention"),
    ("Does losing excess weight help prevent diabetes?", "prevention"),
    ("How can I reduce my chances of getting diabetes?", "prevention"),
    ("Can regular exercise help prevent diabetes?", "prevention"),
    ("What lifestyle changes reduce diabetes risk?", "prevention"),

    # COMPLICATIONS
    ("What are the complications of diabetes?", "complications"),
    ("Can diabetes damage the kidneys?", "complications"),
    ("Does diabetes affect eyesight?", "complications"),
    ("Can diabetes cause nerve damage?", "complications"),
    ("How does diabetes affect the heart?", "complications"),
    ("What happens if diabetes is poorly controlled?", "complications")
]


# 2. Separate queries and labels

queries = [item[0] for item in data]
labels = [item[1] for item in data]


# 3. Display corpus information

print("Total queries:", len(queries))
print("Total intent categories:", len(set(labels)))

print("\nIntent distribution:")

for intent in sorted(set(labels)):
    print(intent, ":", labels.count(intent))