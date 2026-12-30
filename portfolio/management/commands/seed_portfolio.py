from django.core.management.base import BaseCommand
from portfolio.models import Profile, Project, Skill, TimelineItem


class Command(BaseCommand):
    help = 'Seeds the portfolio database with Milan Magrati profile, skills, projects, and timeline.'

    def handle(self, *args, **options):
        Profile.objects.update_or_create(
            id=1,
            defaults={
                'full_name': 'Milan Magrati',
                'role_title': 'AI Engineer',
                'education': 'Bachelor of Engineering in Information Technology',
                'tagline': (
                    'Architecting production-ready LLM applications, autonomous AI agents, '
                    'and high-throughput deep learning systems from research to deployment.'
                ),
                'bio': (
                    'I am Milan Magrati, an AI Engineer with a Bachelor of Engineering in '
                    'Information Technology. I bridge rigorous software engineering fundamentals '
                    'with modern Artificial Intelligence—building grounded RAG systems, multi-agent '
                    'workflows, real-time vision pipelines, and resilient Django backends that turn '
                    'frontier models into dependable products.'
                ),
                'availability_status': 'Available for AI Engineering Roles & Collaborations',
                'is_available': True,
                'location': 'Open to Global Remote & Hybrid',
                'email': 'milan.magrati@ai-engineer.dev',
                'github_url': 'https://github.com/milanmagrati',
                'linkedin_url': 'https://linkedin.com/in/milanmagrati',
                'x_url': 'https://x.com/milanmagrati',
            },
        )

        skills_data = [
            # LLMs & GenAI
            ('LLM Orchestration & Agents', 'genai', 95, 1),
            ('RAG & Hybrid Vector Search', 'genai', 94, 2),
            ('Prompt & Context Engineering', 'genai', 93, 3),
            ('LangGraph / Tool Calling', 'genai', 91, 4),
            ('LLM Evaluation & Guardrails', 'genai', 89, 5),
            # AI & Deep Learning
            ('PyTorch & Deep Learning', 'ai_ml', 93, 6),
            ('Transformers & Fine-Tuning (LoRA)', 'ai_ml', 90, 7),
            ('Computer Vision & OpenCV', 'ai_ml', 88, 8),
            ('Scikit-learn & Classical ML', 'ai_ml', 92, 9),
            ('ONNX / Edge Optimization', 'ai_ml', 85, 10),
            # Python & Django
            ('Python (Async & Systems)', 'backend', 96, 11),
            ('Django & REST Architecture', 'backend', 94, 12),
            ('FastAPI & Inference APIs', 'backend', 91, 13),
            ('HTML5, Modern CSS & JavaScript', 'backend', 90, 14),
            ('PostgreSQL & SQLite', 'backend', 89, 15),
            # MLOps & Data
            ('Docker & Containerization', 'mlops', 88, 16),
            ('Vector Databases (Qdrant / FAISS)', 'mlops', 92, 17),
            ('Model Monitoring & Telemetry', 'mlops', 87, 18),
            ('Git, CI/CD & Linux', 'mlops', 91, 19),
            ('Data Pipelines & Pandas / NumPy', 'mlops', 94, 20),
        ]

        Skill.objects.all().delete()
        for name, category, proficiency, order in skills_data:
            Skill.objects.create(
                name=name,
                category=category,
                proficiency=proficiency,
                order=order,
            )

        projects_data = [
            {
                'title': 'AetherRAG — Hybrid Graph & Multi-Agent Engine',
                'slug': 'aetherrag-hybrid-engine',
                'category': 'genai',
                'tagline': 'Citation-grounded enterprise knowledge retrieval with adaptive query routing.',
                'summary': (
                    'A modular Retrieval-Augmented Generation platform combining dense embeddings, '
                    'BM25 lexical search, cross-encoder reranking, and structured citation verification '
                    'for technical documentation and research corpora.'
                ),
                'problem_statement': (
                    'Standard vector-only RAG pipelines suffer from context fragmentation, '
                    'hallucinated citations, and poor recall on multi-hop technical queries.'
                ),
                'architecture_highlights': (
                    'Dual-stage retrieval fusing dense semantic vectors with BM25 and Reciprocal Rank Fusion\n'
                    'Stateful planner-verifier agent loop validating every generated claim against source chunks\n'
                    'Async Django + streaming SSE interface delivering sub-second time-to-first-token\n'
                    'Automated faithfulness and context-recall scoring harness across 500+ golden queries'
                ),
                'impact_metric': '-62% Latency • 94.8% Faithfulness',
                'tech_stack': 'Python, LangGraph, PyTorch, Qdrant, Django, JavaScript',
                'image_static_path': 'portfolio/images/project-rag.svg',
                'github_url': 'https://github.com/milanmagrati',
                'live_url': '#contact',
                'featured': True,
                'order': 1,
            },
            {
                'title': 'OptiPulse — Real-Time Vision Transformer Inspector',
                'slug': 'optipulse-vision-inspector',
                'category': 'vision',
                'tagline': 'Low-latency defect detection and spatial anomaly mapping at the edge.',
                'summary': (
                    'An end-to-end computer vision inference system leveraging quantized Vision Transformers '
                    'and multi-scale feature fusion to detect micro-defects in live video streams.'
                ),
                'problem_statement': (
                    'High-resolution industrial inspection demands both fine-grained spatial precision '
                    'and deterministic frame rates on constrained edge GPU hardware.'
                ),
                'architecture_highlights': (
                    'Custom PyTorch training pipeline with focal loss and synthetic defect augmentation\n'
                    'INT8 post-training quantization exported cleanly via ONNX Runtime for 3.2x speedup\n'
                    'Real-time telemetry dashboard streaming bounding boxes and confidence heatmaps\n'
                    'Active-learning feedback queue routing low-confidence frames for rapid retraining'
                ),
                'impact_metric': '64 FPS Edge • 97.4% mAP@50',
                'tech_stack': 'PyTorch, OpenCV, ONNX Runtime, FastAPI, Docker',
                'image_static_path': 'portfolio/images/project-vision.svg',
                'github_url': 'https://github.com/milanmagrati',
                'live_url': '#contact',
                'featured': True,
                'order': 2,
            },
            {
                'title': 'EvalForge — LLM Observability & Drift Telemetry',
                'slug': 'evalforge-llm-telemetry',
                'category': 'mlops',
                'tagline': 'Continuous regression testing, cost analytics, and hallucination monitoring.',
                'summary': (
                    'A Django-powered evaluation control plane built to benchmark prompt versions, '
                    'compare foundation models side-by-side, and detect latency or quality drift in production.'
                ),
                'problem_statement': (
                    'Teams shipping LLM features often push prompt or model updates blindly without '
                    'reproducible offline benchmarks or live quality guardrails.'
                ),
                'architecture_highlights': (
                    'Versioned evaluation suites combining deterministic unit assertions with LLM-as-a-Judge\n'
                    'Token cost, P95 latency, and semantic drift tracking persisted in relational time-series tables\n'
                    'CI/CD webhook gate blocking releases when benchmark scores dip below safety thresholds\n'
                    'Clean Django REST backend with interactive HTML/CSS/JS trace inspection views'
                ),
                'impact_metric': '10k+ Evals/hr • Zero Silent Drift',
                'tech_stack': 'Python, Django, PostgreSQL, Redis, Docker, Telemetry',
                'image_static_path': 'portfolio/images/project-mlops.svg',
                'github_url': 'https://github.com/milanmagrati',
                'live_url': '#contact',
                'featured': True,
                'order': 3,
            },
            {
                'title': 'Synthetix — Autonomous Research & Code Copilot',
                'slug': 'synthetix-autonomous-agent',
                'category': 'genai',
                'tagline': 'Tool-augmented reasoning agent for structured literature and repository synthesis.',
                'summary': (
                    'A multi-step autonomous agent capable of parsing technical PDFs, executing sandboxed '
                    'Python analysis, and generating reproducible engineering briefs with verifiable lineage.'
                ),
                'problem_statement': (
                    'Synthesizing insights across dozens of papers and repositories is slow, manual, '
                    'and difficult to keep synchronized with evolving codebases.'
                ),
                'architecture_highlights': (
                    'Structured tool-calling router with strict JSON schema validation and automatic retries\n'
                    'Hierarchical memory manager compressing long-horizon multi-turn research trajectories\n'
                    'Sandboxed execution layer isolating Python data analysis and chart generation\n'
                    'Interactive web client streaming step-by-step reasoning traces in real time'
                ),
                'impact_metric': '3.4x Faster Research Synthesis',
                'tech_stack': 'Python, Function Calling, FastAPI, Django, Vanilla JS',
                'image_static_path': 'portfolio/images/project-agent.svg',
                'github_url': 'https://github.com/milanmagrati',
                'live_url': '#contact',
                'featured': True,
                'order': 4,
            },
        ]

        for proj in projects_data:
            Project.objects.update_or_create(slug=proj['slug'], defaults=proj)

        timeline_data = [
            {
                'item_type': 'education',
                'title': 'Bachelor of Engineering in Information Technology (B.E. IT)',
                'organization': 'Engineering & Information Technology Program',
                'period': 'Undergraduate Degree',
                'description': (
                    'Built a strong foundation in computer systems, software architecture, algorithms, '
                    'networking, and intelligent computing—channeling engineering rigor directly into '
                    'modern Artificial Intelligence and scalable full-stack systems.'
                ),
                'highlights': (
                    'Artificial Intelligence, Machine Learning, Data Structures & Algorithms, '
                    'Software Engineering, Database Systems, Distributed Computing'
                ),
                'order': 1,
            },
            {
                'item_type': 'focus',
                'title': 'AI Engineering & Generative AI Systems',
                'organization': 'LLM Architecture • Agents • Applied Deep Learning',
                'period': 'Core Specialization',
                'description': (
                    'Focused on productionizing Large Language Models, hybrid RAG pipelines, '
                    'fine-tuned transformer architectures, and autonomous tool-using agents with '
                    'measurable evaluation discipline.'
                ),
                'highlights': (
                    'Multi-Agent Systems, Hybrid RAG, PyTorch, Model Evaluation, Guardrails'
                ),
                'order': 2,
            },
            {
                'item_type': 'milestone',
                'title': 'End-to-End AI + Full-Stack Systems Delivery',
                'organization': 'Python • Django • Modern Web Interfaces',
                'period': 'Production Engineering',
                'description': (
                    'Designing complete vertical slices—from data preprocessing and neural network '
                    'training to Django web services, inference APIs, and responsive interactive frontends.'
                ),
                'highlights': (
                    'Django Architecture, REST & Streaming APIs, Dockerized Inference, Interactive UI'
                ),
                'order': 3,
            },
        ]

        TimelineItem.objects.all().delete()
        for item in timeline_data:
            TimelineItem.objects.create(**item)

        self.stdout.write(
            self.style.SUCCESS('Successfully seeded Milan Magrati portfolio data.')
        )
