import math

# =========================================================
# STEP 1: CREATE DATASETS
# =========================================================

RESUMES = [
    {"id": "01", "name": "Arjun Sharma", "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": "02", "name": "Priya Nair", "skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": "03", "name": "Rahul Gupta", "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": "04", "name": "Sneha Patel", "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": "05", "name": "Vikram Singh", "skills": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": "06", "name": "Ananya Krishnan", "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": "07", "name": "Karan Mehta", "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": "08", "name": "Deepika Rao", "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": "09", "name": "Aditya Kumar", "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": "10", "name": "Meera Iyer", "skills": "python, R, statistics, ML, regression, clustering, Power-BI"}
]

JOB_DESCRIPTIONS = [
    {
        "id": "JD1",
        "title": "Kakao (ML Engineer)",
        "skills": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization, NLP, BERT, Feature Engineering, Statistics"
    },
    {
        "id": "JD2",
        "title": "Naver (Backend Engineer)",
        "skills": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes, REST API, CI/CD, Redis"
    },
    {
        "id": "JD3",
        "title": "Line (Frontend Engineer)",
        "skills": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS, Node.js, GraphQL, Redux, Jest, AWS"
    }
]

# =========================================================
# STEP 2: SKILL ALIASES
# =========================================================

SKILL_ALIASES = {
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",

    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",

    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",

    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",

    "feature engineering": "feature_engineering",

    "statistics": "statistics",
    "stats": "statistics",
    "regression": "regression",
    "clustering": "clustering",

    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",

    "pandas": "pandas",
    "numpy": "numpy",

    "react": "react",
    "reacts": "react",
    "reactjs": "react",

    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",

    "redux": "redux",
    "tailwind": "tailwind",

    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",

    "jest": "jest",
    "graphql": "graphql",

    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",

    "flask": "flask",

    "spring boot": "spring_boot",
    "springboot": "spring_boot",

    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",

    "microservices": "microservices",

    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",

    "postgresql": "postgresql",
    "postgres": "postgresql",

    "mongodb": "mongodb",
    "redis": "redis",

    "docker": "docker",

    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",

    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",

    "aws": "aws",

    "android": "android",
    "firebase": "firebase",

    "algorithms": "algorithms",
    "algoritms": "algorithms",

    "data structure": "data_structures",
    "data structures": "data_structures",

    "competitive programming": "competitive_programming",

    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",

    "figma": "figma"
}

# =========================================================
# STEP 3: NORMALIZE SKILLS
# =========================================================

def normalize_skills(skill_string, aliases):

    skills = skill_string.split(",")

    normalized_skills = []

    for skill in skills:

        skill = skill.strip().lower()

        if skill in aliases:
            normalized_skill = aliases[skill]

            if normalized_skill not in normalized_skills:
                normalized_skills.append(normalized_skill)

    return normalized_skills


# Normalize resumes
normalized_resumes = []

print("\n===== NORMALIZED RESUMES =====")

for resume in RESUMES:

    normalized = normalize_skills(resume["skills"], SKILL_ALIASES)

    normalized_resumes.append({
        "id": resume["id"],
        "name": resume["name"],
        "skills": normalized
    })

    print(resume["name"], ":", normalized)


# Normalize job descriptions
normalized_jds = []

print("\n===== NORMALIZED JOB DESCRIPTIONS =====")

for jd in JOB_DESCRIPTIONS:

    normalized = normalize_skills(jd["skills"], SKILL_ALIASES)

    normalized_jds.append({
        "id": jd["id"],
        "title": jd["title"],
        "skills": normalized
    })

    print(jd["title"], ":", normalized)

# =========================================================
# STEP 4: BUILD VOCABULARY
# =========================================================

def build_vocabulary(normalized_resumes):

    vocabulary_set = set()

    for resume in normalized_resumes:

        for skill in resume["skills"]:
            vocabulary_set.add(skill)

    vocabulary = sorted(list(vocabulary_set))

    return vocabulary


vocabulary = build_vocabulary(normalized_resumes)

print("\n===== VOCABULARY =====")
print("Vocabulary Size:", len(vocabulary))

for index, skill in enumerate(vocabulary):
    print(index, ":", skill)

# =========================================================
# STEP 5: DOCUMENT FREQUENCY
# =========================================================

def compute_document_frequency(normalized_resumes, vocabulary):

    df_dict = {}

    for skill in vocabulary:

        count = 0

        for resume in normalized_resumes:

            if skill in resume["skills"]:
                count += 1

        df_dict[skill] = count

    return df_dict


df_dict = compute_document_frequency(normalized_resumes, vocabulary)

print("\n===== DOCUMENT FREQUENCY =====")

for skill in df_dict:
    print(skill, ":", df_dict[skill])

# =========================================================
# STEP 6: COMPUTE IDF
# =========================================================

def compute_idf(df_dict, total_docs):

    idf_dict = {}

    for skill in df_dict:

        df = df_dict[skill]

        idf = math.log(total_docs / df)

        idf_dict[skill] = idf

    return idf_dict


idf_dict = compute_idf(df_dict, 10)

print("\n===== IDF VALUES =====")

for skill in idf_dict:
    print(skill, ":", round(idf_dict[skill], 4))

# =========================================================
# STEP 7: COMPUTE TF-IDF VECTORS
# =========================================================

def compute_tfidf_vectors(normalized_resumes, vocabulary, idf_dict):

    tfidf_vectors = {}

    for resume in normalized_resumes:

        skills = resume["skills"]

        tf = 1 / len(skills)

        vector = []

        for vocab_skill in vocabulary:

            if vocab_skill in skills:

                tfidf = tf * idf_dict[vocab_skill]

            else:
                tfidf = 0

            vector.append(tfidf)

        tfidf_vectors[resume["name"]] = vector

    return tfidf_vectors


tfidf_vectors = compute_tfidf_vectors(
    normalized_resumes,
    vocabulary,
    idf_dict
)

print("\n===== TF-IDF VECTORS =====")

for name in tfidf_vectors:

    print("\n", name)

    rounded_vector = []

    for value in tfidf_vectors[name]:
        rounded_vector.append(round(value, 4))

    print(rounded_vector)

# =========================================================
# STEP 8: BUILD JD VECTORS
# =========================================================

def build_jd_vector(jd_skills, vocabulary):

    vector = []

    for vocab_skill in vocabulary:

        if vocab_skill in jd_skills:
            vector.append(1)

        else:
            vector.append(0)

    return vector


jd_vectors = {}

print("\n===== JD VECTORS =====")

for jd in normalized_jds:

    vector = build_jd_vector(jd["skills"], vocabulary)

    jd_vectors[jd["title"]] = vector

    print("\n", jd["title"])
    print(vector)

# =========================================================
# STEP 9: COSINE SIMILARITY
# =========================================================

def cosine_similarity(vec1, vec2):

    dot_product = 0

    for i in range(len(vec1)):
        dot_product += vec1[i] * vec2[i]

    magnitude1 = 0

    for value in vec1:
        magnitude1 += value * value

    magnitude1 = math.sqrt(magnitude1)

    magnitude2 = 0

    for value in vec2:
        magnitude2 += value * value

    magnitude2 = math.sqrt(magnitude2)

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    similarity = dot_product / (magnitude1 * magnitude2)

    return similarity

# =========================================================
# STEP 10: RANK CANDIDATES
# =========================================================

print("\n===== FINAL RANKINGS =====")

for jd in normalized_jds:

    jd_title = jd["title"]

    jd_vector = jd_vectors[jd_title]

    scores = []

    for resume_name in tfidf_vectors:

        resume_vector = tfidf_vectors[resume_name]

        similarity = cosine_similarity(
            resume_vector,
            jd_vector
        )

        scores.append(
            (resume_name, similarity)
        )

    scores.sort(
        key=lambda x: (-x[1], x[0])
    )

    top_3 = scores[:3]

    print("\n" + jd["id"] + " — " + jd_title)

    output = []

    for candidate_name, score in top_3:

        output.append(
            candidate_name + "(" + str(round(score, 2)) + ")"
        )

    print(", ".join(output))
