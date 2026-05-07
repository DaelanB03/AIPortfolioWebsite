from django.db import migrations


def seed_portfolio(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Skill = apps.get_model("portfolio", "Skill")

    projects = [
        {
            "title": "Chatbot Project",
            "slug": "chatbot-project",
            "summary": "A conversational assistant that answers user questions with clear, structured responses.",
            "business_problem": "Many small teams lose time answering repeated questions manually. A chatbot can reduce response time and give users consistent answers without waiting for a person to be available.",
            "description": "This project explored how prompt design, conversation flow, and Python structure can create a useful AI assistant experience.",
            "category": "chatbot",
            "tools_used": "Python, OpenAI-style prompting, CLI workflow, conversation design",
            "key_features": "Friendly conversational responses\nReusable prompt structure\nClear fallback behavior for uncertain questions\nSimple Python organization",
            "contribution": "I designed the assistant behavior, wrote the Python script, tested sample questions, and refined the response style for clarity.",
            "challenges": "The biggest challenge was keeping responses helpful without making the chatbot overconfident when the user asked vague or incomplete questions.",
            "lessons_learned": "I learned that good AI tools depend as much on instruction design and guardrails as they do on the model itself.",
            "image": "portfolio/img/syllabus-bot-screenshot.png",
            "featured": True,
        },
        {
            "title": "n8n Agent Workflow Project",
            "slug": "n8n-agent-workflow-project",
            "summary": "An automation workflow that connects triggers, AI processing, and follow-up actions.",
            "business_problem": "Manual handoffs between apps slow teams down and create missed steps. Automation can standardize repetitive workflows and free people for higher-value work.",
            "description": "The workflow used n8n to model an AI-assisted process from intake to action, showing how low-code tools can orchestrate real business tasks.",
            "category": "automation",
            "tools_used": "n8n, AI Agent node, webhooks, workflow automation, prompt design",
            "key_features": "Trigger-based workflow start\nAI decision or summarization step\nConnected action nodes\nRepeatable automation path",
            "contribution": "I mapped the workflow, configured the major nodes, tested data moving between steps, and explained how the automation creates operational value.",
            "challenges": "The biggest challenge was making sure each node passed data in the exact shape the next step expected.",
            "lessons_learned": "I learned to think of AI as one part of a larger system: triggers, data formatting, routing, and outcomes all matter.",
            "featured": True,
        },
        {
            "title": "LangChain Agent Project",
            "slug": "langchain-agent-project",
            "summary": "A Python agent that uses LangChain patterns to reason through tasks and tool-style steps.",
            "business_problem": "Some user requests require more than a single response; they require planning, tool use, and step-by-step execution. Agent frameworks help structure those workflows.",
            "description": "This project introduced agent concepts, chains, prompts, and tool-like behavior for building more capable AI applications in Python.",
            "category": "agent",
            "tools_used": "Python, LangChain, prompts, agents, terminal testing",
            "key_features": "Agent-style task flow\nPrompt templates\nPython-based experimentation\nReasoning and response structure",
            "contribution": "I built and tested the LangChain script, adjusted prompts, and connected the technical behavior to real support or research use cases.",
            "challenges": "The biggest challenge was understanding where the framework adds value versus where plain Python is simpler.",
            "lessons_learned": "I learned that frameworks are most useful when they organize complexity, not when they hide the basics.",
            "featured": True,
        },
        {
            "title": "Google AI Studio Media Project",
            "slug": "google-ai-studio-media-project",
            "summary": "A media-generation project using AI prompts to create or transform visual content.",
            "business_problem": "Marketing, training, and product teams often need quick visual concepts before investing in full production assets. AI media tools can speed up early ideation.",
            "description": "This project focused on prompt-driven media generation and how to evaluate AI-created visuals for audience, clarity, and brand fit.",
            "category": "media",
            "tools_used": "Google AI Studio, Gemini, prompt writing, image/media evaluation",
            "key_features": "Prompt-to-media iteration\nVisual concept development\nAudience-focused review\nClear explanation of creative choices",
            "contribution": "I wrote prompts, compared outputs, selected the strongest result, and reflected on how media AI can support business communication.",
            "challenges": "The biggest challenge was turning a broad creative idea into specific prompt details that produced consistent results.",
            "lessons_learned": "I learned that effective media prompting requires constraints, context, and a clear definition of success.",
            "featured": False,
        },
        {
            "title": "Machine Learning Project (scikit-learn)",
            "slug": "machine-learning-project-scikit-learn",
            "summary": "A supervised learning project using scikit-learn to train, evaluate, and explain a model.",
            "business_problem": "Organizations use historical data to make better predictions, but raw data needs cleaning, model selection, evaluation, and plain-language explanation before it is useful.",
            "description": "This project used Python machine learning libraries to load data, train a model, compare results, and communicate what the model learned.",
            "category": "machine-learning",
            "tools_used": "Python, scikit-learn, pandas, matplotlib, Jupyter-style workflow",
            "key_features": "Dataset loading and exploration\nTrain/test split\nModel fitting and evaluation\nInterpretation of model performance",
            "contribution": "I implemented the modeling workflow, ran experiments, reviewed metrics, and translated the results into business-friendly language.",
            "challenges": "The biggest challenge was avoiding the trap of only getting code to run and instead asking whether the model results were meaningful.",
            "lessons_learned": "I learned that machine learning work needs evaluation discipline and careful explanation, not just an accuracy number.",
            "featured": False,
        },
        {
            "title": "Campus SkillSwap Django Project",
            "slug": "campus-skillswap-django-project",
            "summary": "A Django marketplace where students can list, discover, and exchange skills on campus.",
            "business_problem": "Students often have useful skills but no simple campus-centered way to find peers who can teach, trade, or collaborate.",
            "description": "Campus SkillSwap demonstrates a full Django application with marketplace listings, user account flow, templates, and database-backed records.",
            "category": "django",
            "tools_used": "Django, Python, SQLite, Bootstrap, authentication, CRUD views",
            "key_features": "Skill listing pages\nCreate, update, and delete flows\nUser registration and login\nReusable templates and navigation",
            "contribution": "I built the Django models, views, forms, URLs, and templates that power the marketplace experience.",
            "challenges": "The biggest challenge was keeping user flows organized across multiple apps while preserving clean URLs and templates.",
            "lessons_learned": "I learned how Django's model-view-template pattern helps turn an idea into a maintainable web application.",
            "image": "portfolio/img/campus-skillswap-marketplace.png",
            "featured": False,
        },
    ]

    for data in projects:
        Project.objects.update_or_create(slug=data["slug"], defaults=data)

    skills = [
        ("Python", "Programming", 88, "Used across chatbot, LangChain, machine learning, and automation projects."),
        ("Django", "Web Development", 84, "Built database-backed pages, URL routing, templates, admin, and authentication."),
        ("HTML/CSS", "Web Development", 82, "Created responsive templates and a custom visual system for the portfolio."),
        ("scikit-learn", "Machine Learning", 76, "Loaded data, trained models, evaluated results, and explained performance."),
        ("LangChain", "AI Workflows", 72, "Experimented with agent-style patterns and prompt orchestration."),
        ("n8n", "AI Workflows", 74, "Designed automation flows connecting triggers, AI steps, and actions."),
        ("Prompt Design", "AI Communication", 86, "Refined instructions, constraints, and output expectations across projects."),
        ("Technical Storytelling", "Professional Skills", 90, "Structured each project around problem, contribution, challenge, and value."),
    ]
    for name, category, confidence, evidence in skills:
        Skill.objects.update_or_create(name=name, defaults={"category": category, "confidence": confidence, "evidence": evidence})


def unseed_portfolio(apps, schema_editor):
    apps.get_model("portfolio", "Project").objects.all().delete()
    apps.get_model("portfolio", "Skill").objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]
    operations = [migrations.RunPython(seed_portfolio, unseed_portfolio)]


