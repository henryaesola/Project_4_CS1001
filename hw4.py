import sys
import build_data
import hw3

from data import CountyDemographics


# Part A
SUPPORTED_FIELDS = {
    "Education.Bachelor's Degree or Higher",
    "Education.High School or Higher",
    "Ethnicities.American Indian and Alaska Native Alone",
    "Ethnicities.Asian Alone",
    "Ethnicities.Black Alone",
    "Ethnicities.Hispanic or Latino",
    "Ethnicities.Native Hawaiian and Other Pacific Islander Alone",
    "Ethnicities.Two or More Races",
    "Ethnicities.White Alone",
    "Ethnicities.White Alone, not Hispanic or Latino",
    "Income.Persons Below Poverty Level"
}


def parse_operation(line: str, line_number: int) -> tuple[str, list[str | float]] | None:
    """Return a parsed operation, or None for blank or invalid lines."""
    cleaned = line.strip()

    if cleaned == "":
        return None

    parts = cleaned.split(":")
    parts = [part.strip() for part in parts]
    operation_name = parts[0]

    if operation_name == "display" or operation_name == "population-total":
        if len(parts) != 1:
            print(f"Line {line_number}: {operation_name} takes no arguments")
            return None

        return (operation_name, [])

    if operation_name == "filter-state":
        if len(parts) != 2:
            print(f"Line {line_number}: filter-state needs one state")
            return None

        state = parts[1]

        if state == "":
            print(f"Line {line_number}: missing state abbreviation")
            return None

        return (operation_name, [state])

    if operation_name == "population" or operation_name == "percent":
        if len(parts) != 2:
            print(f"Line {line_number}: {operation_name} needs one field")
            return None

        field = parts[1]

        if field not in SUPPORTED_FIELDS:
            print(f"Line {line_number}: unsupported field")
            return None

        return (operation_name, [field])

    if operation_name == "filter-gt" or operation_name == "filter-lt":
        if len(parts) != 3:
            print(f"Line {line_number}: " f"{operation_name} needs a field and number")
            return None

        field = parts[1]

        if field not in SUPPORTED_FIELDS:
            print(f"Line {line_number}: unsupported field")
            return None

        try:
            threshold = float(parts[2])
        except ValueError:
            print(f"Line {line_number}: invalid numeric argument")
            return None

        return (operation_name, [field, threshold])

    print(f"Line {line_number}: unknown operation")
    return None


# Part B
def display_counties(counties: list[CountyDemographics]) -> None:
    """Print readable information for every county."""
    for county in counties:
        print(f"{county.county}, {county.state}")
        print(f"  Age: {county.age}")
        print(f"  Education: {county.education}")
        print(f"  Ethnicities: {county.ethnicities}")
        print(f"  Income: {county.income}")
        print(f"  Population: {county.population}")


def filter_greater_than(counties: list[CountyDemographics], field: str, threshold: float) -> list[CountyDemographics]:
    """Return counties whose requested field is greater than threshold."""
    if field.startswith("Education."):
        key = field[len("Education."):]
        return hw3.education_greater_than(counties, key, threshold)

    if field.startswith("Ethnicities."):
        key = field[len("Ethnicities."):]
        return hw3.ethnicity_greater_than(counties, key, threshold)

    return hw3.below_poverty_level_greater_than(counties, threshold)


def filter_less_than(counties: list[CountyDemographics], field: str, threshold: float) -> list[CountyDemographics]:
    """Return counties whose requested field is less than threshold."""
    if field.startswith("Education."):
        key = field[len("Education."):]
        return hw3.education_less_than(counties, key, threshold)

    if field.startswith("Ethnicities."):
        key = field[len("Ethnicities."):]
        return hw3.ethnicity_less_than(counties, key, threshold)

    return hw3.below_poverty_level_less_than(counties, threshold)


def population_for_field(counties: list[CountyDemographics], field: str) -> float:
    """Return estimated population for one supported demographic field."""
    if field.startswith("Education."):
        key = field[len("Education."):]
        return hw3.population_by_education(counties, key)

    if field.startswith("Ethnicities."):
        key = field[len("Ethnicities."):]
        return hw3.population_by_ethnicity(counties, key)

    return hw3.population_below_poverty_level(counties)


def percent_for_field(counties: list[CountyDemographics], field: str) -> float:
    """Return population-weighted percentage for one supported field."""
    if field.startswith("Education."):
        key = field[len("Education."):]
        return hw3.percent_by_education(counties, key)

    if field.startswith("Ethnicities."):
        key = field[len("Ethnicities."):]
        return hw3.percent_by_ethnicity(counties, key)

    return hw3.percent_below_poverty_level(counties)


def execute_operation(current_counties: list[CountyDemographics], operation: tuple[str, list[str | float]]) -> list[CountyDemographics]:
    """Execute one valid operation and return the current county list."""
    operation_name, arguments = operation

    if operation_name == "display":
        display_counties(current_counties)

    elif operation_name == "filter-state":
        state = arguments[0]

        current_counties = hw3.filter_by_state(current_counties, state)

        print(f"Filter: state == {state} " f"({len(current_counties)} entries)")

    elif operation_name == "filter-gt":
        field = arguments[0]
        threshold = arguments[1]

        current_counties = filter_greater_than(current_counties, field, threshold)

        print(f"Filter: {field} gt {threshold:g} " f"({len(current_counties)} entries)")

    elif operation_name == "filter-lt":
        field = arguments[0]
        threshold = arguments[1]

        current_counties = filter_less_than(current_counties, field, threshold)

        print(f"Filter: {field} lt {threshold:g} " f"({len(current_counties)} entries)")

    elif operation_name == "population-total":
        result = hw3.population_total(current_counties)
        print(f"2014 population: {result}")

    elif operation_name == "population":
        field = arguments[0]
        result = population_for_field(current_counties, field)
        print(f"2014 {field} population: {result}")

    elif operation_name == "percent":
        field = arguments[0]
        total_population = hw3.population_total(current_counties)

        if total_population == 0:
            print(
                f"Error: cannot calculate {field} percentage "
                f"because total population is zero"
            )
        else:
            result = percent_for_field(current_counties, field)
            print(f"2014 {field} percentage: {result}")

    return current_counties


def main() -> None:
    """Read an operations file and process its operations in order."""
    if len(sys.argv) != 2:
        print("Error: expected exactly one operations-file path")
        return

    operations_path = sys.argv[1]

    try:
        with open(operations_path, encoding="utf-8") as file:
            current_counties = build_data.get_data()

            print(f"Initial entries: {len(current_counties)}")

            for line_number, line in enumerate(file, start=1):
                operation = parse_operation(line, line_number)

                if operation is not None:
                    current_counties = execute_operation(
                        current_counties,
                        operation
                    )

    except FileNotFoundError:
        print(f"Error: could not open {operations_path}")


if __name__ == "__main__":
    main()

"""
parse_operation
Purpose: Read and validate one operation-file line.
Input: A line of text and its one-based line number.
Output: A parsed operation tuple, or None for a blank or invalid line.

display_counties
Purpose: Print readable demographic information for supplied counties.
Input: A list of CountyDemographics objects.
Output: None; information is printed.

filter_greater_than
Purpose: Return counties whose requested demographic field is strictly above a threshold.
Input: Counties, a supported field name, and a numeric threshold.
Output: A new list of matching CountyDemographics objects.

filter_less_than
Purpose: Return counties whose requested demographic field is strictly below a threshold.
Input: Counties, a supported field name, and a numeric threshold.
Output: A new list of matching CountyDemographics objects.

population_for_field
Purpose: Calculate the estimated population for one supported demographic field.
Input: Counties and a supported field name.
Output: Estimated population as a float.

percent_for_field
Purpose: Calculate the population-weighted percentage for one supported field.
Input: Counties and a supported field name.
Output: Population-weighted percentage as a float.

execute_operation
Purpose: Execute one valid parsed operation on the current counties.
Input: The current county list and one parsed operation.
Output: The current county list after the operation; only filters replace it.

main
Purpose: Run the county-demographics operations processor.
Input: One command-line argument containing an operations-file path.
Output: None; the program prints required results and errors.
"""