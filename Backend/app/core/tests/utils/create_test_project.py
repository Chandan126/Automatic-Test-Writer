def create_test_project(db):
    project_res = db.post("/projects/", json={"name": "Test Project", "description": "Test desc"})
    project_id = project_res.json()["id"]
    return project_id