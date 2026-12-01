import unittest


import unittest

class AgentTest_post_job(unittest.TestCase):

    def test_post_job_1(self):
        marketplace = JobMarketplace()
        marketplace.post_job("Software Engineer", "ABC Company", ['requirement1', 'requirement2'])
        self.assertEqual(
            marketplace.job_listings,
            [{'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['requirement1', 'requirement2']}]
        )

    def test_post_job_2(self):
        marketplace = JobMarketplace()
        result = marketplace.post_job("Data Analyst", "XYZ Corp", ['SQL'])
        self.assertIsNone(result)

    def test_post_job_3(self):
        marketplace = JobMarketplace()
        marketplace.post_job("Software Engineer", "ABC Company", ['requirement1'])
        marketplace.post_job("Product Manager", "DEF Ltd", ['requirement2', 'requirement3'])
        self.assertEqual(
            marketplace.job_listings,
            [
                {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['requirement1']},
                {'job_title': 'Product Manager', 'company': 'DEF Ltd', 'requirements': ['requirement2', 'requirement3']}
            ]
        )

    def test_post_job_4(self):
        marketplace = JobMarketplace()
        marketplace.post_job("Designer", "Studio Co", [])
        self.assertEqual(len(marketplace.job_listings), 1)
        job = marketplace.job_listings[0]
        self.assertEqual(set(job.keys()), {'job_title', 'company', 'requirements'})
        self.assertEqual(job['job_title'], "Designer")
        self.assertEqual(job['company'], "Studio Co")
        self.assertEqual(job['requirements'], [])

    def test_post_job_5(self):
        marketplace = JobMarketplace()
        marketplace.submit_resume("Tom", ['skill1'], "experience")
        marketplace.post_job("Software Engineer", "ABC Company", ['requirement1'])
        self.assertEqual(
            marketplace.resumes,
            [{'name': 'Tom', 'skills': ['skill1'], 'experience': 'experience'}]
        )
        self.assertEqual(
            marketplace.job_listings,
            [{'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['requirement1']}]
        )

import unittest

class AgentTest_remove_job(unittest.TestCase):

    def test_remove_job_1(self):
        marketplace = JobMarketplace()
        marketplace.job_listings = [{"job_title": "Software Engineer", "company": "ABC Company", "requirements": ['requirement1', 'requirement2']}]
        marketplace.remove_job(marketplace.job_listings[0])
        self.assertEqual(marketplace.job_listings, [])

    def test_remove_job_2(self):
        marketplace = JobMarketplace()
        marketplace.job_listings = [
            {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['requirement1']},
            {'job_title': 'Product Manager', 'company': 'DEF Ltd', 'requirements': ['requirement2', 'requirement3']}
        ]
        marketplace.remove_job(marketplace.job_listings[0])
        self.assertEqual(
            marketplace.job_listings,
            [{'job_title': 'Product Manager', 'company': 'DEF Ltd', 'requirements': ['requirement2', 'requirement3']}]
        )

    def test_remove_job_3(self):
        marketplace = JobMarketplace()
        marketplace.job_listings = [{"job_title": "Data Analyst", "company": "XYZ Corp", "requirements": ['SQL']}]
        result = marketplace.remove_job(marketplace.job_listings[0])
        self.assertIsNone(result)

    def test_remove_job_4(self):
        marketplace = JobMarketplace()
        marketplace.job_listings = [
            {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['requirement1']},
            {'job_title': 'Product Manager', 'company': 'DEF Ltd', 'requirements': ['requirement2']},
            {'job_title': 'Designer', 'company': 'Studio Co', 'requirements': []}
        ]
        marketplace.remove_job(marketplace.job_listings[1])
        self.assertEqual(
            marketplace.job_listings,
            [
                {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['requirement1']},
                {'job_title': 'Designer', 'company': 'Studio Co', 'requirements': []}
            ]
        )

    def test_remove_job_5(self):
        marketplace = JobMarketplace()
        marketplace.resumes = [{"name": "Tom", "skills": ['skill1', 'skill2'], "experience": "experience"}]
        marketplace.job_listings = [{"job_title": "Software Engineer", "company": "ABC Company", "requirements": ['skill1', 'skill2']}]
        marketplace.remove_job(marketplace.job_listings[0])
        self.assertEqual(
            marketplace.resumes,
            [{'name': 'Tom', 'skills': ['skill1', 'skill2'], 'experience': 'experience'}]
        )
        self.assertEqual(marketplace.job_listings, [])

import unittest

class AgentTest_submit_resume(unittest.TestCase):

    def test_submit_resume_1(self):
        marketplace = JobMarketplace()
        marketplace.submit_resume("Tom", ['skill1', 'skill2'], "experience")
        self.assertEqual(
            marketplace.resumes,
            [{'name': 'Tom', 'skills': ['skill1', 'skill2'], 'experience': 'experience'}]
        )

    def test_submit_resume_2(self):
        marketplace = JobMarketplace()
        result = marketplace.submit_resume("Anna", ['python'], "5 years")
        self.assertIsNone(result)

    def test_submit_resume_3(self):
        marketplace = JobMarketplace()
        marketplace.submit_resume("Tom", ['skill1'], "experience")
        marketplace.submit_resume("Anna", ['skill2', 'skill3'], "two years")
        self.assertEqual(
            marketplace.resumes,
            [
                {'name': 'Tom', 'skills': ['skill1'], 'experience': 'experience'},
                {'name': 'Anna', 'skills': ['skill2', 'skill3'], 'experience': 'two years'}
            ]
        )

    def test_submit_resume_4(self):
        marketplace = JobMarketplace()
        marketplace.submit_resume("Lee", [], "")
        self.assertEqual(len(marketplace.resumes), 1)
        resume = marketplace.resumes[0]
        self.assertEqual(set(resume.keys()), {'name', 'skills', 'experience'})
        self.assertEqual(resume['name'], "Lee")
        self.assertEqual(resume['skills'], [])
        self.assertEqual(resume['experience'], "")

    def test_submit_resume_5(self):
        marketplace = JobMarketplace()
        marketplace.post_job("Software Engineer", "ABC Company", ['skill1'])
        marketplace.submit_resume("Tom", ['skill1'], "experience")
        self.assertEqual(
            marketplace.job_listings,
            [{'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1']}]
        )
        self.assertEqual(
            marketplace.resumes,
            [{'name': 'Tom', 'skills': ['skill1'], 'experience': 'experience'}]
        )

import unittest

class AgentTest_withdraw_resume(unittest.TestCase):

    def test_withdraw_resume_1(self):
        marketplace = JobMarketplace()
        marketplace.resumes = [{"name": "Tom", "skills": ['skill1', 'skill2'], "experience": "experience"}]
        marketplace.withdraw_resume(marketplace.resumes[0])
        self.assertEqual(marketplace.resumes, [])

    def test_withdraw_resume_2(self):
        marketplace = JobMarketplace()
        marketplace.submit_resume("Anna", ['python'], "5 years")
        result = marketplace.withdraw_resume(marketplace.resumes[0])
        self.assertIsNone(result)

    def test_withdraw_resume_3(self):
        marketplace = JobMarketplace()
        marketplace.resumes = [
            {'name': 'Tom', 'skills': ['skill1'], 'experience': 'experience'},
            {'name': 'Anna', 'skills': ['skill2', 'skill3'], 'experience': 'two years'},
            {'name': 'Lee', 'skills': [], 'experience': ''}
        ]
        marketplace.withdraw_resume(marketplace.resumes[1])
        self.assertEqual(
            marketplace.resumes,
            [
                {'name': 'Tom', 'skills': ['skill1'], 'experience': 'experience'},
                {'name': 'Lee', 'skills': [], 'experience': ''}
            ]
        )

    def test_withdraw_resume_4(self):
        marketplace = JobMarketplace()
        marketplace.post_job("Software Engineer", "ABC Company", ['skill1'])
        marketplace.submit_resume("Tom", ['skill1'], "experience")
        marketplace.withdraw_resume(marketplace.resumes[0])
        self.assertEqual(
            marketplace.job_listings,
            [{'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1']}]
        )
        self.assertEqual(marketplace.resumes, [])

    def test_withdraw_resume_5(self):
        marketplace = JobMarketplace()
        marketplace.resumes = [{"name": "Tom", "skills": ['skill1', 'skill2'], "experience": "experience"}]
        marketplace.withdraw_resume({"name": "Tom", "skills": ['skill1', 'skill2'], "experience": "experience"})
        self.assertEqual(marketplace.resumes, [])

import unittest

class AgentTest_search_jobs(unittest.TestCase):

    def test_search_jobs_1(self):
        marketplace = JobMarketplace()
        marketplace.job_listings = [{"job_title": "Software Engineer", "company": "ABC Company", "requirements": ['skill1', 'skill2']}]
        self.assertEqual(
            marketplace.search_jobs("skill1"),
            [{'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1', 'skill2']}]
        )

    def test_search_jobs_2(self):
        marketplace = JobMarketplace()
        marketplace.job_listings = [{"job_title": "Software Engineer", "company": "ABC Company", "requirements": ['skill1', 'skill2']}]
        self.assertEqual(marketplace.search_jobs("skill9"), [])

    def test_search_jobs_3(self):
        marketplace = JobMarketplace()
        marketplace.job_listings = [
            {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1', 'skill2']},
            {'job_title': 'Data Analyst', 'company': 'XYZ Corp', 'requirements': ['skill3']},
            {'job_title': 'Backend Developer', 'company': 'QRS Inc', 'requirements': ['skill1']}
        ]
        self.assertEqual(
            marketplace.search_jobs("skill1"),
            [
                {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1', 'skill2']},
                {'job_title': 'Backend Developer', 'company': 'QRS Inc', 'requirements': ['skill1']}
            ]
        )

    def test_search_jobs_4(self):
        marketplace = JobMarketplace()
        marketplace.job_listings = [
            {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1']},
            {'job_title': 'Product Manager', 'company': 'DEF Ltd', 'requirements': ['requirement2', 'requirement3']}
        ]
        result = marketplace.search_jobs("requirement3")
        self.assertEqual(
            result,
            [{'job_title': 'Product Manager', 'company': 'DEF Ltd', 'requirements': ['requirement2', 'requirement3']}]
        )
        self.assertEqual(len(result), 1)

    def test_search_jobs_5(self):
        marketplace = JobMarketplace()
        result = marketplace.search_jobs("skill1")
        self.assertIsInstance(result, list)
        self.assertEqual(result, [])

import unittest

class AgentTest_get_job_applicants(unittest.TestCase):

    def test_get_job_applicants_1(self):
        marketplace = JobMarketplace()
        marketplace.resumes = [{"name": "Tom", "skills": ['skill1', 'skill2'], "experience": "experience"}]
        marketplace.job_listings = [{"job_title": "Software Engineer", "company": "ABC Company", "requirements": ['skill1', 'skill2']}]
        self.assertEqual(
            marketplace.get_job_applicants(marketplace.job_listings[0]),
            [{'name': 'Tom', 'skills': ['skill1', 'skill2'], 'experience': 'experience'}]
        )

    def test_get_job_applicants_2(self):
        marketplace = JobMarketplace()
        marketplace.resumes = [
            {'name': 'Tom', 'skills': ['skill1', 'skill2'], 'experience': 'experience'},
            {'name': 'Anna', 'skills': ['skill9'], 'experience': 'two years'}
        ]
        job = {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1', 'skill2']}
        marketplace.job_listings = [job]
        self.assertEqual(
            marketplace.get_job_applicants(job),
            [{'name': 'Tom', 'skills': ['skill1', 'skill2'], 'experience': 'experience'}]
        )

    def test_get_job_applicants_3(self):
        marketplace = JobMarketplace()
        job = {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1', 'skill2']}
        marketplace.job_listings = [job]
        self.assertEqual(marketplace.get_job_applicants(job), [])

    def test_get_job_applicants_4(self):
        marketplace = JobMarketplace()
        marketplace.resumes = [
            {'name': 'Tom', 'skills': ['skill1', 'skill2', 'skill3'], 'experience': 'experience'},
            {'name': 'Lee', 'skills': ['skill5'], 'experience': ''},
            {'name': 'Anna', 'skills': ['skill2', 'skill1'], 'experience': 'two years'}
        ]
        job = {'job_title': 'Software Engineer', 'company': 'ABC Company', 'requirements': ['skill1', 'skill2']}
        marketplace.job_listings = [job]
        result = marketplace.get_job_applicants(job)
        self.assertIsInstance(result, list)
        self.assertEqual(
            result,
            [
                {'name': 'Tom', 'skills': ['skill1', 'skill2', 'skill3'], 'experience': 'experience'},
                {'name': 'Anna', 'skills': ['skill2', 'skill1'], 'experience': 'two years'}
            ]
        )

    def test_get_job_applicants_5(self):
        marketplace = JobMarketplace()
        marketplace.resumes = [{'name': 'Tom', 'skills': ['skill1', 'skill2'], 'experience': 'experience'}]
        job = {'job_title': 'Data Analyst', 'company': 'XYZ Corp', 'requirements': ['SQL']}
        marketplace.job_listings = [job]
        self.assertEqual(marketplace.get_job_applicants(job), [])