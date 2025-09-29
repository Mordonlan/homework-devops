import functions

def test_add_exercise():
    exercises = []
    exercises.append({"name": "Running", "calories": 300})
    assert len(exercises) == 1
    assert exercises[0]["name"] == "Running"

def test_total_calories():
    exercises = [
        {"name": "Running", "calories": 300},
        {"name": "Cycling", "calories": 200},
    ]
    total = sum(e["calories"] for e in exercises)
    assert total == 500

if __name__ == "__main__":
    import pytest
    pytest.main()
