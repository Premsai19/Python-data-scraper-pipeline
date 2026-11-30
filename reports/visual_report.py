"""
Visual HTML Report & Dashboard Generator.
Creates a self-contained, interactive HTML dashboard with Chart.js charts and live search.
"""

import json
from datetime import datetime
from pathlib import Path
import pandas as pd
from config import REPORTS_DIR
from logger import logger
from pipeline.analyzer import MarketAnalyzer

class ReportGenerator:
    """Generates modern visual analytics reports from cleaned data."""

    @classmethod
    def generate_dashboard(cls, df: pd.DataFrame, output_name: str = "market_intelligence_report.html") -> Path:
        """
        Builds a comprehensive HTML dashboard containing KPI cards, charts, and job table.
        
        Args:
            df: Cleaned pandas DataFrame.
            output_name: Output filename.
            
        Returns:
            Path to the generated HTML file.
        """
        kpis = MarketAnalyzer.generate_kpis(df)
        top_skills = MarketAnalyzer.get_top_skills(df, top_n=8)
        salary_by_skill = MarketAnalyzer.get_salary_by_skill(df, [s["skill"] for s in top_skills])
        loc_dist = MarketAnalyzer.get_location_distribution(df)

        skill_labels = [s["skill"] for s in top_skills]
        skill_counts = [s["count"] for s in top_skills]
        
        sal_labels = [s["skill"] for s in salary_by_skill]
        sal_values = [s["avg_salary"] for s in salary_by_skill]

        loc_labels = list(loc_dist.keys())
        loc_counts = list(loc_dist.values())

        # Prepare table rows
        table_rows = []
        for _, row in df.iterrows():
            sal_display = f"${row['avg_salary']:,.0f}" if pd.notna(row.get('avg_salary')) else "Not Disclosed"
            skills_badge = "".join([f'<span class="badge">{s}</span>' for s in row.get('matched_skills', [])])
            table_rows.append(f"""
                <tr>
                    <td><strong>{row.get('title', '')}</strong></td>
                    <td>{row.get('company', '')}</td>
                    <td><span class="loc-pill loc-{row.get('location_type', 'other').lower()}">{row.get('location', '')}</span></td>
                    <td class="sal-cell">{sal_display}</td>
                    <td>{skills_badge}</td>
                    <td>{row.get('posted_date', '')}</td>
                </tr>
            """)

        html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python Developer Market Intelligence</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        :root {{
            --bg: #0f172a;
            --surface: #1e293b;
            --surface-hover: #334155;
            --primary: #38bdf8;
            --primary-hover: #0ea5e9;
            --accent: #a855f7;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --success: #10b981;
            --border: #334155;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
        body {{ background-color: var(--bg); color: var(--text-main); padding: 2rem; line-height: 1.5; }}
        .header {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 1.5rem; margin-bottom: 2rem; flex-wrap: wrap; gap: 1rem; }}
        .header h1 {{ font-size: 1.8rem; background: linear-gradient(135deg, #38bdf8, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }}
        .timestamp {{ color: var(--text-muted); font-size: 0.9rem; }}
        
        /* KPI Cards */
        .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1.25rem; margin-bottom: 2rem; }}
        .kpi-card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 1.25rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.2); transition: transform 0.2s; }}
        .kpi-card:hover {{ transform: translateY(-3px); }}
        .kpi-title {{ color: var(--text-muted); font-size: 0.85rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.05em; }}
        .kpi-value {{ font-size: 2rem; font-weight: 700; margin-top: 0.5rem; color: #fff; }}
        .kpi-subtext {{ font-size: 0.8rem; color: var(--primary); margin-top: 0.25rem; }}

        /* Charts Section */
        .charts-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(360px, 1fr)); gap: 1.5rem; margin-bottom: 2.5rem; }}
        .chart-card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.2); }}
        .chart-card h3 {{ font-size: 1.1rem; margin-bottom: 1rem; color: var(--text-main); font-weight: 600; }}

        /* Table Section */
        .table-section {{ background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.2); }}
        .table-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.25rem; flex-wrap: wrap; gap: 1rem; }}
        .search-box {{ background: #0f172a; border: 1px solid var(--border); border-radius: 8px; padding: 0.6rem 1rem; color: #fff; width: 280px; font-size: 0.9rem; }}
        .search-box:focus {{ outline: none; border-color: var(--primary); }}
        table {{ width: 100%; border-collapse: collapse; text-align: left; font-size: 0.9rem; }}
        th {{ background: #1e293b; color: var(--text-muted); font-weight: 600; padding: 0.85rem 1rem; border-bottom: 2px solid var(--border); text-transform: uppercase; font-size: 0.75rem; }}
        td {{ padding: 0.85rem 1rem; border-bottom: 1px solid var(--border); vertical-align: middle; }}
        tr:hover td {{ background: var(--surface-hover); }}
        
        /* Badges & Tags */
        .badge {{ display: inline-block; background: #0369a1; color: #e0f2fe; padding: 0.2rem 0.5rem; border-radius: 4px; font-size: 0.75rem; margin: 0.15rem; font-weight: 500; }}
        .loc-pill {{ padding: 0.2rem 0.6rem; border-radius: 20px; font-size: 0.75rem; font-weight: 600; display: inline-block; }}
        .loc-remote {{ background: rgba(16, 185, 129, 0.2); color: #34d399; }}
        .loc-hybrid {{ background: rgba(245, 158, 11, 0.2); color: #fbbf24; }}
        .loc-other {{ background: rgba(148, 163, 184, 0.2); color: #cbd5e1; }}
        .sal-cell {{ font-weight: 600; color: #38bdf8; }}
    </style>
</head>
<body>
    <header class="header">
        <div>
            <h1>Python Developer Market Intelligence</h1>
            <p style="color: var(--text-muted); margin-top: 0.25rem;">Automated Web Scraper & Data Pipeline Analytics</p>
        </div>
        <div class="timestamp">
            Last Updated: <strong>{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</strong>
        </div>
    </header>

    <!-- KPI Metric Cards -->
    <section class="kpi-grid">
        <div class="kpi-card">
            <div class="kpi-title">Total Jobs Analyzed</div>
            <div class="kpi-value">{kpis['total_jobs']}</div>
            <div class="kpi-subtext">Deduplicated records</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Average Salary</div>
            <div class="kpi-value">${kpis['avg_salary']:,.0f}</div>
            <div class="kpi-subtext">{kpis['salaries_disclosed_count']} postings with salary</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Median Salary</div>
            <div class="kpi-value">${kpis['median_salary']:,.0f}</div>
            <div class="kpi-subtext">Base market midpoint</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Remote Share</div>
            <div class="kpi-value">{kpis['remote_percentage']}%</div>
            <div class="kpi-subtext">Fully remote opportunities</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-title">Top In-Demand Skill</div>
            <div class="kpi-value" style="font-size: 1.6rem; color: #a855f7;">{kpis['top_skill']}</div>
            <div class="kpi-subtext">Highest frequency mention</div>
        </div>
    </section>

    <!-- Charts Grid -->
    <section class="charts-grid">
        <div class="chart-card">
            <h3>Top In-Demand Python Ecosystem Skills</h3>
            <canvas id="skillsChart" height="230"></canvas>
        </div>
        <div class="chart-card">
            <h3>Average Salary by Key Skill (USD)</h3>
            <canvas id="salaryChart" height="230"></canvas>
        </div>
        <div class="chart-card">
            <h3>Work Arrangement Distribution</h3>
            <canvas id="locationChart" height="230"></canvas>
        </div>
    </section>

    <!-- Detailed Listings Table -->
    <section class="table-section">
        <div class="table-header">
            <h3>Analyzed Job Postings ({len(df)} Records)</h3>
            <input type="text" id="searchInput" class="search-box" placeholder="Search by title, company, skill...">
        </div>
        <div style="overflow-x: auto;">
            <table id="jobsTable">
                <thead>
                    <tr>
                        <th>Job Title</th>
                        <th>Company</th>
                        <th>Location</th>
                        <th>Estimated Salary</th>
                        <th>Extracted Skills</th>
                        <th>Date Posted</th>
                    </tr>
                </thead>
                <tbody>
                    {"".join(table_rows)}
                </tbody>
            </table>
        </div>
    </section>

    <script>
        // Skills Frequency Chart
        new Chart(document.getElementById('skillsChart'), {{
            type: 'bar',
            data: {{
                labels: {json.dumps(skill_labels)},
                datasets: [{{
                    label: 'Job Postings Count',
                    data: {json.dumps(skill_counts)},
                    backgroundColor: 'rgba(56, 189, 248, 0.8)',
                    borderColor: '#38bdf8',
                    borderWidth: 1,
                    borderRadius: 6
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ display: false }} }},
                scales: {{
                    y: {{ beginAtZero: true, grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }},
                    x: {{ grid: {{ display: false }}, ticks: {{ color: '#94a3b8' }} }}
                }}
            }}
        }});

        // Salary by Skill Chart
        new Chart(document.getElementById('salaryChart'), {{
            type: 'bar',
            data: {{
                labels: {json.dumps(sal_labels)},
                datasets: [{{
                    label: 'Avg Salary ($)',
                    data: {json.dumps(sal_values)},
                    backgroundColor: 'rgba(168, 85, 247, 0.8)',
                    borderColor: '#a855f7',
                    borderWidth: 1,
                    borderRadius: 6
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ display: false }} }},
                scales: {{
                    y: {{ beginAtZero: false, grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }},
                    x: {{ grid: {{ display: false }}, ticks: {{ color: '#94a3b8' }} }}
                }}
            }}
        }});

        // Location Donut Chart
        new Chart(document.getElementById('locationChart'), {{
            type: 'doughnut',
            data: {{
                labels: {json.dumps(loc_labels)},
                datasets: [{{
                    data: {json.dumps(loc_counts)},
                    backgroundColor: ['#10b981', '#f59e0b', '#64748b', '#3b82f6'],
                    borderWidth: 0
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{
                    legend: {{ position: 'bottom', labels: {{ color: '#94a3b8' }} }}
                }}
            }}
        }});

        // Client-side search filter
        document.getElementById('searchInput').addEventListener('keyup', function() {{
            const filter = this.value.toLowerCase();
            const rows = document.querySelectorAll('#jobsTable tbody tr');
            rows.forEach(row => {{
                const text = row.innerText.toLowerCase();
                row.style.display = text.includes(filter) ? '' : 'none';
            }});
        }});
    </script>
</body>
</html>
"""
        out_path = REPORTS_DIR / output_name
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html_template)
        logger.info(f"Visual dashboard generated successfully at {out_path}")
        return out_path
