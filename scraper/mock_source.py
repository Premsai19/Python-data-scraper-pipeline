"""
Mock HTML data source for testing and reliable offline pipeline demonstrations.
Provides realistic job listings with varied salaries, locations, skill tags, and descriptions.
"""

MOCK_JOB_LISTINGS_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>TechJobs Hub - Python Careers</title>
</head>
<body>
    <div class="jobs-container">
        <!-- Job Card 1 -->
        <article class="job-card" data-id="job-101">
            <h2 class="job-title"><a href="https://example.com/jobs/101">Senior Python Backend Engineer</a></h2>
            <div class="company-info">
                <span class="company-name">Apex Cloud Systems</span>
                <span class="location">Remote, US</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$140,000 - $175,000 / year</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-20</span>
            </div>
            <p class="job-description">
                We are looking for a Senior Python Developer with strong expertise in FastAPI, PostgreSQL, and Docker.
                You will design scalable microservices on AWS and optimize SQL queries for high-throughput APIs.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">FastAPI</span>
                <span class="tag">PostgreSQL</span>
                <span class="tag">Docker</span>
                <span class="tag">AWS</span>
            </div>
        </article>

        <!-- Job Card 2 -->
        <article class="job-card" data-id="job-102">
            <h2 class="job-title"><a href="https://example.com/jobs/102">Python Data Engineer</a></h2>
            <div class="company-info">
                <span class="company-name">DataStream Analytics</span>
                <span class="location">New York, NY (Hybrid)</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$125,000 - $155,000</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-22</span>
            </div>
            <p class="job-description">
                Join our big data team! Required skills: Python, Pandas, NumPy, and Kafka.
                Experience building ETL pipelines and automated web scrapers with Celery and Redis.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">Pandas</span>
                <span class="tag">NumPy</span>
                <span class="tag">Kafka</span>
                <span class="tag">Redis</span>
            </div>
        </article>

        <!-- Job Card 3 -->
        <article class="job-card" data-id="job-103">
            <h2 class="job-title"><a href="https://example.com/jobs/103">Full Stack Python & Django Developer</a></h2>
            <div class="company-info">
                <span class="company-name">Fintech Innovations Inc</span>
                <span class="location">San Francisco, CA</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$130,000 - $160,000 / yr</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-25</span>
            </div>
            <p class="job-description">
                Building secure financial web portals using Python, Django, REST API, and PostgreSQL.
                Docker and CI/CD automation experience preferred.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">Django</span>
                <span class="tag">REST API</span>
                <span class="tag">PostgreSQL</span>
                <span class="tag">Docker</span>
            </div>
        </article>

        <!-- Job Card 4 -->
        <article class="job-card" data-id="job-104">
            <h2 class="job-title"><a href="https://example.com/jobs/104">Junior Python Developer</a></h2>
            <div class="company-info">
                <span class="company-name">NextGen Software Labs</span>
                <span class="location">Remote</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$75,000 - $95,000</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-26</span>
            </div>
            <p class="job-description">
                Great opportunity for early-career developers. Work with Python, Flask, Git, and Linux.
                Write unit tests with PyTest and maintain RESTful web services.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">Flask</span>
                <span class="tag">Git</span>
                <span class="tag">Linux</span>
                <span class="tag">PyTest</span>
            </div>
        </article>

        <!-- Job Card 5 -->
        <article class="job-card" data-id="job-105">
            <h2 class="job-title"><a href="https://example.com/jobs/105">Lead AI & Machine Learning Engineer</a></h2>
            <div class="company-info">
                <span class="company-name">NeuralWave AI</span>
                <span class="location">Austin, TX</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$165,000 - $210,000 / year</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-24</span>
            </div>
            <p class="job-description">
                Develop predictive models and LLM microservices.
                Core stack: Python, Machine Learning, PyTest, FastAPI, Docker, and Kubernetes on GCP.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">Machine Learning</span>
                <span class="tag">FastAPI</span>
                <span class="tag">Docker</span>
                <span class="tag">Kubernetes</span>
            </div>
        </article>

        <!-- Job Card 6 (Missing explicit salary, realistic edge case) -->
        <article class="job-card" data-id="job-106">
            <h2 class="job-title"><a href="https://example.com/jobs/106">Python Automation & DevOps Specialist</a></h2>
            <div class="company-info">
                <span class="company-name">CloudBridge Global</span>
                <span class="location">London, UK (Remote)</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">Competitive</span>
                <span class="employment-type">Contract</span>
                <span class="posted-date">2026-11-27</span>
            </div>
            <p class="job-description">
                Automate cloud infrastructure and continuous deployment pipelines using Python scripting,
                Linux, Docker, AWS, and CI/CD workflows.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">Linux</span>
                <span class="tag">Docker</span>
                <span class="tag">AWS</span>
                <span class="tag">CI/CD</span>
            </div>
        </article>

        <!-- Job Card 7 -->
        <article class="job-card" data-id="job-107">
            <h2 class="job-title"><a href="https://example.com/jobs/107">Backend Software Engineer (FastAPI)</a></h2>
            <div class="company-info">
                <span class="company-name">Vanguard HealthTech</span>
                <span class="location">Remote, US</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$115k - $145k</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-21</span>
            </div>
            <p class="job-description">
                Build HIPAA-compliant backend services using FastAPI, SQLAlchemy, and PostgreSQL.
                Strong background with Redis caching and PyTest test-driven development.
            </p>
            <div class="tags">
                <span class="tag">FastAPI</span>
                <span class="tag">Python</span>
                <span class="tag">SQLAlchemy</span>
                <span class="tag">PostgreSQL</span>
                <span class="tag">Redis</span>
            </div>
        </article>

        <!-- Job Card 8 (Duplicate to test deduplication logic) -->
        <article class="job-card" data-id="job-101-dup">
            <h2 class="job-title"><a href="https://example.com/jobs/101">Senior Python Backend Engineer</a></h2>
            <div class="company-info">
                <span class="company-name">Apex Cloud Systems</span>
                <span class="location">Remote, US</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$140,000 - $175,000 / year</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-20</span>
            </div>
            <p class="job-description">
                Duplicate posting of Senior Python Backend Engineer for deduplication verification.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">FastAPI</span>
            </div>
        </article>

        <!-- Job Card 9 -->
        <article class="job-card" data-id="job-109">
            <h2 class="job-title"><a href="https://example.com/jobs/109">Python Web Scraper & Data Specialist</a></h2>
            <div class="company-info">
                <span class="company-name">MarketPulse Intelligence</span>
                <span class="location">Chicago, IL</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$90,000 - $120,000</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-18</span>
            </div>
            <p class="job-description">
                Seeking a Python developer experienced with BeautifulSoup, Pandas, and SQLite/PostgreSQL.
                Responsible for scheduled web crawlers, data cleaning, and CSV/JSON reporting.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">Pandas</span>
                <span class="tag">PostgreSQL</span>
                <span class="tag">Git</span>
            </div>
        </article>

        <!-- Job Card 10 -->
        <article class="job-card" data-id="job-110">
            <h2 class="job-title"><a href="https://example.com/jobs/110">Senior Cloud Platform Engineer</a></h2>
            <div class="company-info">
                <span class="company-name">SaaS Matrix</span>
                <span class="location">Seattle, WA (Remote)</span>
            </div>
            <div class="job-details">
                <span class="salary-tag">$150,000 - $190,000</span>
                <span class="employment-type">Full-time</span>
                <span class="posted-date">2026-11-23</span>
            </div>
            <p class="job-description">
                Looking for senior Python engineers to architect Kubernetes platforms, AWS Lambda functions,
                Docker containers, and CI/CD pipelines.
            </p>
            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">Kubernetes</span>
                <span class="tag">Docker</span>
                <span class="tag">AWS</span>
                <span class="tag">CI/CD</span>
            </div>
        </article>
    </div>
</body>
</html>
"""
