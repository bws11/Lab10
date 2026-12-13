from Exercise_3.exercise_3 import has_changed
import hashlib

def test_changes():
    fake_user_input: str = "hello, world"
    fake_hash = hashlib.sha256(fake_user_input.encode()).hexdigest()
    
    real_user_input: str = "hello"
    real_hash = hashlib.sha256(real_user_input.encode()).hexdigest()
    
    assert has_changed(real_user_input, real_hash) == False
    assert has_changed(real_user_input, fake_hash) == True
    
    assert has_changed(fake_user_input, fake_hash) == False
    assert has_changed(fake_user_input, real_hash) == True