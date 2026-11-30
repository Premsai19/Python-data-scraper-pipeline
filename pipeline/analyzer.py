"""
Market Analytics Module.
Calculates skill frequency, salary distributions, and market intelligence metrics using Pandas.
"""

from typing import Dict, Any, List
import pandas as pd
from logger import logger

class MarketAnalyzer:
    """Analyzes cleaned job datasets to derive insights on skills, salaries, and hiring trends."""

    @staticmethod
    def get_top_skills(df: pd.DataFrame, top_n: int = 10) -> List[Dict[str, Any]]:
        """Calculates the most frequently requested skills across all job postings."""
        if df.empty or "matched_skills" not in df.columns:
            return []

        all_skills = []
        for skills_list in df["matched_skills"]:
            if isinstance(skills_list, list):
                all_skills.extend(skills_list)

        skill_series = pd.Series(all_skills)
        if skill_series.empty:
            return []

        top_counts = skill_series.value_counts().head(top_n)
        return [{"skill": skill, "count": int(count), "percentage": round((count / len(df)) * 100, 1)}
                for skill, count in top_counts.items()]

    @staticmethod
    def get_salary_by_skill(df: pd.DataFrame, top_skills: List[str]) -> List[Dict[str, Any]]:
        """Calculates average salary for each of the top skills."""
        if df.empty or "avg_salary" not in df.columns:
            return []

        results = []
        df_valid_sal = df.dropna(subset=["avg_salary"])

        for skill in top_skills:
            # Mask jobs that include this skill
            mask = df_valid_sal["matched_skills"].apply(lambda sl: skill in sl if isinstance(sl, list) else False)
            skill_jobs = df_valid_sal[mask]
            if not skill_jobs.empty:
                avg_val = round(skill_jobs["avg_salary"].mean(), 2)
                results.append({
                    "skill": skill,
                    "avg_salary": avg_val,
                    "jobs_sampled": len(skill_jobs)
                })

        results.sort(key=lambda x: x["avg_salary"], reverse=True)
        return results

    @staticmethod
    def get_location_distribution(df: pd.DataFrame) -> Dict[str, int]:
        """Calculates breakdown by location category (Remote, Hybrid, Onsite)."""
        if df.empty or "location_type" not in df.columns:
            return {}
        counts = df["location_type"].value_counts().to_dict()
        return {k: int(v) for k, v in counts.items()}

    @classmethod
    def generate_kpis(cls, df: pd.DataFrame) -> Dict[str, Any]:
        """Computes executive summary KPIs for reports and dashboard."""
        if df.empty:
            return {
                "total_jobs": 0,
                "avg_salary": 0,
                "median_salary": 0,
                "remote_percentage": 0,
                "top_skill": "N/A"
            }

        total_jobs = len(df)
        valid_salaries = df["avg_salary"].dropna()
        avg_sal = round(valid_salaries.mean(), 2) if not valid_salaries.empty else 0.0
        med_sal = round(valid_salaries.median(), 2) if not valid_salaries.empty else 0.0

        remote_count = (df["location_type"] == "Remote").sum()
        remote_pct = round((remote_count / total_jobs) * 100, 1) if total_jobs > 0 else 0.0

        top_skills = cls.get_top_skills(df, top_n=1)
        top_skill_name = top_skills[0]["skill"] if top_skills else "N/A"

        kpis = {
            "total_jobs": total_jobs,
            "avg_salary": avg_sal,
            "median_salary": med_sal,
            "remote_percentage": remote_pct,
            "top_skill": top_skill_name,
            "salaries_disclosed_count": len(valid_salaries)
        }
        logger.info(f"Generated market KPIs: {kpis}")
        return kpis
