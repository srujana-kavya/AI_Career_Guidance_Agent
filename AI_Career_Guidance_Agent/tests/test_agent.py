import unittest

from agent import build_student_profile, recommend_careers


class CareerAgentTests(unittest.TestCase):
    def test_returns_requested_number_of_careers(self):
        profile = build_student_profile("Test", "B.Tech", ["Python"], ["Data"], "Beginner", 5, "")
        self.assertEqual(len(recommend_careers(profile, top_n=3)), 3)

    def test_matching_skills_increase_data_analyst_score(self):
        profile = build_student_profile(
            "Test", "B.Tech", ["Python", "SQL", "Excel", "Statistics"],
            ["Data", "Business", "Visualization"], "Beginner", 5, "Data Analyst"
        )
        results = recommend_careers(profile, top_n=6)
        analyst = next(item for item in results if item["career"] == "Data Analyst")
        self.assertGreater(analyst["score"], 0)
        self.assertIn("sql", analyst["matched_skills"])

    def test_empty_profile_still_returns_recommendations(self):
        profile = build_student_profile("", "Other", [], [], "Beginner", 1, "")
        results = recommend_careers(profile)
        self.assertTrue(results)
        self.assertTrue(all(0 <= item["score"] <= 100 for item in results))


if __name__ == "__main__":
    unittest.main()
