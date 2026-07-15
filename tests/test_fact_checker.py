from app.services.fact_checker import verify_topic


def test_fact_checker():

    result = verify_topic("Blockchain")

    assert result["topic"] == "Blockchain"
    assert len(result["summary"]) > 0