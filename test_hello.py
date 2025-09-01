from Hello import say_Hello

def test_say_Hello():
    result = say_Hello("Afifa")
    assert result == "Hello, Afifa!"