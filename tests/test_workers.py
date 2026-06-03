from app.main import Worker
def test_create_worker():
    worker = Worker(
        id=1,
        nom="Jean",
        qualification="Électricien",
        anciennete=5
    )
    assert worker.nom == "Jean"

def test_create_worker2():
    worker = Worker(
        id=1,
        nom="Jean",
        qualification="Électricien",
        anciennete=5
    )
    assert not worker.anciennete != 5
