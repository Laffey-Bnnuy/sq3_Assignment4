from movie_booking.cli import main


def test_demo_runs(capsys):
    assert main([]) == 0
    out = capsys.readouterr().out
    assert "Booking successful" in out and "Movie sold out" in out


def test_single_booking_success_and_failure(capsys):
    assert main(["--seats", "20", "--age", "25", "--tickets", "2"]) == 0
    assert main(["--seats", "20", "--age", "10", "--tickets", "1"]) == 1