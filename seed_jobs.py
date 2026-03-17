from backend.database import JobDatabase
from backend.embedding import EmbeddingModel

jobs = [
    {"id": "1", "title": "Backend Engineer", "desc": "Python Django REST APIs microservices AWS"},
    {"id": "2", "title": "Frontend Developer", "desc": "React JS HTML CSS JavaScript UI UX"},
    {"id": "3", "title": "Data Scientist", "desc": "Machine Learning Python pandas numpy scikit-learn"},
    {"id": "4", "title": "AI Engineer", "desc": "Deep Learning NLP Transformers PyTorch TensorFlow"},
    {"id": "5", "title": "DevOps Engineer", "desc": "Docker Kubernetes CI CD AWS Linux"},
    {"id": "6", "title": "Full Stack Developer", "desc": "MERN stack MongoDB Express React Node"},
    {"id": "7", "title": "Software Engineer", "desc": "Java Spring Boot Microservices REST APIs"},
    {"id": "8", "title": "Cloud Engineer", "desc": "AWS Azure GCP cloud infrastructure DevOps"},
    {"id": "9", "title": "Cyber Security Analyst", "desc": "Network security ethical hacking penetration testing"},
    {"id": "10", "title": "Mobile App Developer", "desc": "Android iOS Flutter React Native mobile apps"},

    {"id": "11", "title": "Data Analyst", "desc": "SQL Excel Power BI Tableau data visualization"},
    {"id": "12", "title": "Machine Learning Engineer", "desc": "ML models deployment pipelines feature engineering"},
    {"id": "13", "title": "UI UX Designer", "desc": "Figma Adobe XD wireframes prototyping user experience"},
    {"id": "14", "title": "Game Developer", "desc": "Unity Unreal Engine C# game design graphics"},
    {"id": "15", "title": "Blockchain Developer", "desc": "Solidity Ethereum smart contracts web3"},
    {"id": "16", "title": "QA Engineer", "desc": "Testing automation Selenium manual testing bug tracking"},
    {"id": "17", "title": "System Administrator", "desc": "Linux Windows servers networking troubleshooting"},
    {"id": "18", "title": "Embedded Systems Engineer", "desc": "C C++ microcontrollers IoT hardware programming"},
    {"id": "19", "title": "AR VR Developer", "desc": "Augmented Reality Virtual Reality Unity 3D"},
    {"id": "20", "title": "Technical Support Engineer", "desc": "Customer support troubleshooting IT helpdesk"},

    {"id": "21", "title": "Database Administrator", "desc": "MySQL PostgreSQL database optimization backups"},
    {"id": "22", "title": "Big Data Engineer", "desc": "Hadoop Spark Kafka data pipelines distributed systems"},
    {"id": "23", "title": "Site Reliability Engineer", "desc": "Monitoring scaling reliability cloud systems"},
    {"id": "24", "title": "Product Manager", "desc": "Agile Scrum roadmap stakeholder communication"},
    {"id": "25", "title": "Business Analyst", "desc": "Requirements gathering data analysis stakeholder reports"},
    {"id": "26", "title": "Network Engineer", "desc": "Routing switching Cisco networking protocols"},
    {"id": "27", "title": "AI Researcher", "desc": "Deep learning research NLP computer vision"},
    {"id": "28", "title": "Robotics Engineer", "desc": "Automation robotics control systems sensors"},
    {"id": "29", "title": "Cloud Architect", "desc": "Cloud design AWS architecture scalability security"},
    {"id": "30", "title": "Security Engineer", "desc": "Cybersecurity risk assessment penetration testing"},

    {"id": "31", "title": "Web Developer", "desc": "HTML CSS JavaScript responsive design frontend"},
    {"id": "32", "title": "iOS Developer", "desc": "Swift iOS apps mobile development Apple ecosystem"},
    {"id": "33", "title": "Android Developer", "desc": "Kotlin Java Android SDK mobile apps"},
    {"id": "34", "title": "ERP Consultant", "desc": "SAP ERP business processes implementation"},
    {"id": "35", "title": "Digital Marketing Specialist", "desc": "SEO SEM social media marketing analytics"},
    {"id": "36", "title": "Content Writer", "desc": "Technical writing blogs documentation SEO content"},
    {"id": "37", "title": "IT Project Manager", "desc": "Project planning execution risk management"},
    {"id": "38", "title": "Automation Engineer", "desc": "Scripting automation Python shell scripting CI CD"},
    {"id": "39", "title": "Data Engineer", "desc": "ETL pipelines SQL big data processing"},
    {"id": "40", "title": "Computer Vision Engineer", "desc": "Image processing OpenCV deep learning vision models"},

    {"id": "41", "title": "NLP Engineer", "desc": "Natural language processing transformers text analytics"},
    {"id": "42", "title": "AI Chatbot Developer", "desc": "Conversational AI chatbot NLP dialog systems"},
    {"id": "43", "title": "Penetration Tester", "desc": "Ethical hacking vulnerability assessment security testing"},
    {"id": "44", "title": "Game Designer", "desc": "Game mechanics storytelling level design"},
    {"id": "45", "title": "Software Tester", "desc": "Manual testing automation test cases QA"},
    {"id": "46", "title": "Cloud Security Engineer", "desc": "Cloud security IAM encryption AWS security"},
    {"id": "47", "title": "IoT Developer", "desc": "Internet of Things sensors embedded systems connectivity"},
    {"id": "48", "title": "Technical Architect", "desc": "System design scalable architecture solutions"},
    {"id": "49", "title": "IT Consultant", "desc": "Technology consulting business solutions IT strategy"},
    {"id": "50", "title": "AI Data Annotator", "desc": "Data labeling annotation machine learning datasets"},

    {"id": "51", "title": "Research Engineer", "desc": "R&D AI ML experiments innovation"},
    {"id": "52", "title": "Python Developer", "desc": "Python programming scripting automation backend"},
    {"id": "53", "title": "Java Developer", "desc": "Core Java Spring Boot enterprise applications"},
    {"id": "54", "title": "React Developer", "desc": "React hooks frontend UI development JavaScript"},
    {"id": "55", "title": "DevSecOps Engineer", "desc": "Security DevOps CI CD pipelines automation"}
]

db = JobDatabase()
emb = EmbeddingModel()

texts = [j["desc"] for j in jobs]
ids = [j["id"] for j in jobs]
meta = [{"title": j["title"], "source": "internal"} for j in jobs]

embeddings = [emb.embed_text(t) for t in texts]

db.insert_jobs(ids, texts, embeddings, meta)

print("✅ 55 Jobs Seeded Successfully")