import os

def test_read_data_and_summarize():
    path = os.path.join('data', 'sample_readings.csv')
    records = None
    # Import via package
    from scripts import read_data, summarize
    records = read_data(path)
    assert len(records) == 2
    elevations = [float(r['elevation_m']) for r in records]
    assert min(elevations) == 320.0
    assert max(elevations) == 850.0
