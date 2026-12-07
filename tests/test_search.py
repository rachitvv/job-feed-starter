from jobfeed.feed import search

def job(**kw):
    return {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune",
            "experience": "Fresher", "posted_on": "2026-11-01", **kw}

def test_filters_by_city_alias_and_title():
    jobs = [job(city="bangalore"), job(title="Sales Executive", city="Bengaluru"), job()]
    got = search(jobs, city=" BANGALORE ", role_contains="analyst")
    assert [(j["title"], j["city"]) for j in got] == [("Data Analyst", "Bengaluru")]

def test_newest_first():
    jobs = [job(), job(company="Kite", posted_on="2026-11-20")]
    assert [j["company"] for j in search(jobs)] == ["Kite", "Acme Labs"]

def test_senior_copy_does_not_hide_fresher_post():
    jobs = [job(experience="5+ years", posted_on="2026-11-20"), job()]
    assert [j["experience"] for j in search(jobs)] == ["Fresher"]

def test_fresher_only_false_includes_senior():
    jobs = [job(experience="5+ years")]
    assert search(jobs) == [] and len(search(jobs, fresher_only=False)) == 1
