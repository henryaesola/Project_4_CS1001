import unittest

from data import CountyDemographics
from hw4 import (parse_operation, filter_greater_than, filter_less_than, population_for_field, percent_for_field)

def make_county(name: str, state: str, population: int, bachelors: float, hispanic: float, poverty: float) -> CountyDemographics:
    return CountyDemographics({}, name, {"Bachelor's Degree or Higher": bachelors, "High School or Higher": 90.0}, {"Hispanic or Latino": hispanic}, {"Persons Below Poverty Level": poverty}, {"2014 Population": population}, state)

class TestParseOperation(unittest.TestCase):

    def test_parse_display(self):
        result = parse_operation("display\n", 1)

        self.assertEqual(("display", []), result)

    def test_parse_filter_gt(self):
        result = parse_operation("filter-gt:Education.Bachelor's Degree or Higher:60", 1)

        self.assertEqual(("filter-gt", ["Education.Bachelor's Degree or Higher", 60.0]), result)

def setUp(self):
    self.first = make_county("First", "CA", 100, 70.0, 20.0, 10.0)
    self.second = make_county("Second", "CA", 200, 40.0, 50.0, 25.0)
    self.counties = [self.first, self.second]

class TestFilterGreaterThan(unittest.TestCase):

    def setUp(self):
        self.first = make_county("First", "CA", 100, 70.0, 20.0, 10.0)
        self.second = make_county("Second", "CA", 200, 40.0, 50.0, 25.0)
        self.counties = [self.first, self.second]

    def test_education_greater_than(self):
        result = filter_greater_than(self.counties, "Education.Bachelor's Degree or Higher", 60.0)

        self.assertEqual([self.first], result)

    def test_ethnicity_greater_than(self):
        result = filter_greater_than(self.counties, "Ethnicities.Hispanic or Latino", 30.0)

        self.assertEqual([self.second], result)

class TestFilterLessThan(unittest.TestCase):

    def setUp(self):
        self.first = make_county("First", "CA", 100, 70.0, 20.0, 10.0)
        self.second = make_county("Second", "CA", 200, 40.0, 50.0, 25.0)
        self.counties = [self.first, self.second]

    def test_education_less_than(self):
        result = filter_less_than(self.counties, "Education.Bachelor's Degree or Higher", 60.0)

        self.assertEqual([self.second], result)

    def test_poverty_less_than(self):
        result = filter_less_than(self.counties, "Income.Persons Below Poverty Level", 20.0)

        self.assertEqual([self.first], result)

class TestPopulationForField(unittest.TestCase):

    def setUp(self):
        self.first = make_county("First", "CA", 100, 70.0, 20.0, 10.0)
        self.second = make_county("Second", "CA", 200, 40.0, 50.0, 25.0)
        self.counties = [self.first, self.second]

    def test_education_population(self):
        result = population_for_field(self.counties, "Education.Bachelor's Degree or Higher")

        self.assertAlmostEqual(150.0, result)

    def test_ethnicity_population(self):
        result = population_for_field(self.counties, "Ethnicities.Hispanic or Latino")

        self.assertAlmostEqual(120.0, result)

class TestPercentForField(unittest.TestCase):

    def setUp(self):
        self.first = make_county("First", "CA", 100, 70.0, 20.0, 10.0)
        self.second = make_county("Second", "CA", 200, 40.0, 50.0, 25.0)
        self.counties = [self.first, self.second]

    def test_education_percent(self):
        result = percent_for_field(self.counties, "Education.Bachelor's Degree or Higher")

        self.assertAlmostEqual(50.0, result)

    def test_poverty_percent(self):
        result = percent_for_field(self.counties, "Income.Persons Below Poverty Level")

        self.assertAlmostEqual(20.0, result)

if __name__ == "__main__":
    unittest.main()
