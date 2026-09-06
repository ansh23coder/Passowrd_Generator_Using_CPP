import unittest
from password_generator import PasswordGenerator
import string


class TestPasswordGenerator(unittest.TestCase):
    """Unit tests for PasswordGenerator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.generator = PasswordGenerator()
    
    # Basic Generation Tests
    def test_generate_default_password(self):
        """Test default password generation."""
        password = self.generator.generate_password()
        self.assertEqual(len(password), 12)
        self.assertTrue(any(c in string.ascii_uppercase for c in password))
        self.assertTrue(any(c in string.ascii_lowercase for c in password))
        self.assertTrue(any(c in string.digits for c in password))
    
    def test_password_length(self):
        """Test password respects specified length."""
        for length in [8, 16, 32, 64]:
            password = self.generator.generate_password(length=length)
            self.assertEqual(len(password), length)
    
    def test_password_contains_uppercase(self):
        """Test password can contain uppercase letters."""
        password = self.generator.generate_password(
            length=100,
            use_uppercase=True,
            use_lowercase=False,
            use_digits=False
        )
        self.assertTrue(any(c in string.ascii_uppercase for c in password))
    
    def test_password_contains_lowercase(self):
        """Test password can contain lowercase letters."""
        password = self.generator.generate_password(
            length=100,
            use_uppercase=False,
            use_lowercase=True,
            use_digits=False
        )
        self.assertTrue(any(c in string.ascii_lowercase for c in password))
    
    def test_password_contains_digits(self):
        """Test password can contain digits."""
        password = self.generator.generate_password(
            length=100,
            use_uppercase=False,
            use_lowercase=False,
            use_digits=True
        )
        self.assertTrue(any(c in string.digits for c in password))
    
    def test_password_contains_special(self):
        """Test password can contain special characters."""
        password = self.generator.generate_password(
            length=100,
            use_uppercase=False,
            use_lowercase=False,
            use_digits=False,
            use_special=True
        )
        self.assertTrue(any(c in self.generator.special_chars for c in password))
    
    def test_exclude_ambiguous_characters(self):
        """Test exclusion of ambiguous characters."""
        password = self.generator.generate_password(
            length=100,
            exclude_ambiguous=True
        )
        for char in password:
            self.assertNotIn(char, self.generator.ambiguous_chars)
    
    def test_minimum_requirements(self):
        """Test minimum character requirements are met."""
        password = self.generator.generate_password(
            length=20,
            min_uppercase=2,
            min_lowercase=2,
            min_digits=2,
            min_special=2,
            use_special=True
        )
        self.assertEqual(len(password), 20)
        
        uppercase_count = sum(1 for c in password if c in string.ascii_uppercase)
        lowercase_count = sum(1 for c in password if c in string.ascii_lowercase)
        digit_count = sum(1 for c in password if c in string.digits)
        special_count = sum(1 for c in password if c in self.generator.special_chars)
        
        self.assertGreaterEqual(uppercase_count, 2)
        self.assertGreaterEqual(lowercase_count, 2)
        self.assertGreaterEqual(digit_count, 2)
        self.assertGreaterEqual(special_count, 2)
    
    def test_minimum_requirement_too_long(self):
        """Test error when minimum requirements exceed password length."""
        with self.assertRaises(ValueError):
            self.generator.generate_password(
                length=8,
                min_uppercase=3,
                min_lowercase=3,
                min_digits=3,
                min_special=3,
                use_special=True
            )
    
    # Randomness Tests
    def test_passwords_are_different(self):
        """Test that generated passwords are different each time."""
        passwords = [self.generator.generate_password() for _ in range(10)]
        unique_passwords = set(passwords)
        self.assertEqual(len(unique_passwords), 10)
    
    # Strength Analysis Tests
    def test_strength_analysis_structure(self):
        """Test strength analysis returns correct structure."""
        password = "TestPassword123!"
        strength = self.generator.calculate_strength(password)
        
        self.assertIn("strength", strength)
        self.assertIn("entropy", strength)
        self.assertIn("time_to_crack", strength)
        self.assertIn("charset_size", strength)
        self.assertIn("possible_combinations", strength)
    
    def test_strength_very_weak(self):
        """Test strength rating for very weak password."""
        password = "abc"
        strength = self.generator.calculate_strength(password)
        self.assertEqual(strength["strength"], "Very Weak")
    
    def test_strength_very_strong(self):
        """Test strength rating for very strong password."""
        password = "AaBbCcDdEeFfGgHhIiJj1234567890!@#$%"
        strength = self.generator.calculate_strength(password)
        self.assertEqual(strength["strength"], "Very Strong")
    
    def test_entropy_increases_with_length(self):
        """Test that entropy increases with password length."""
        password_short = self.generator.generate_password(length=8)
        password_long = self.generator.generate_password(length=16)
        
        strength_short = self.generator.calculate_strength(password_short)
        strength_long = self.generator.calculate_strength(password_long)
        
        self.assertLess(strength_short["entropy"], strength_long["entropy"])
    
    def test_entropy_increases_with_charset(self):
        """Test that entropy increases with larger character set."""
        password_limited = self.generator.generate_password(
            length=20,
            use_uppercase=False,
            use_lowercase=True,
            use_digits=False,
            use_special=False
        )
        password_expanded = self.generator.generate_password(
            length=20,
            use_uppercase=True,
            use_lowercase=True,
            use_digits=True,
            use_special=True
        )
        
        strength_limited = self.generator.calculate_strength(password_limited)
        strength_expanded = self.generator.calculate_strength(password_expanded)
        
        self.assertLess(strength_limited["entropy"], strength_expanded["entropy"])
    
    # Password Validation Tests
    def test_validate_strong_password(self):
        """Test validation of a strong password."""
        password = "TestPassword123!"
        is_valid, failed = self.generator.validate_password(password)
        self.assertTrue(is_valid)
        self.assertEqual(len(failed), 0)
    
    def test_validate_weak_password(self):
        """Test validation of a weak password."""
        password = "abc"
        is_valid, failed = self.generator.validate_password(password, min_length=8)
        self.assertFalse(is_valid)
        self.assertGreater(len(failed), 0)
    
    def test_validate_missing_uppercase(self):
        """Test validation detects missing uppercase."""
        password = "testpassword123"
        is_valid, failed = self.generator.validate_password(
            password,
            require_uppercase=True
        )
        self.assertFalse(is_valid)
        self.assertTrue(any("uppercase" in msg.lower() for msg in failed))
    
    def test_validate_missing_lowercase(self):
        """Test validation detects missing lowercase."""
        password = "TESTPASSWORD123"
        is_valid, failed = self.generator.validate_password(
            password,
            require_lowercase=True
        )
        self.assertFalse(is_valid)
        self.assertTrue(any("lowercase" in msg.lower() for msg in failed))
    
    def test_validate_missing_digits(self):
        """Test validation detects missing digits."""
        password = "TestPassword"
        is_valid, failed = self.generator.validate_password(
            password,
            require_digits=True
        )
        self.assertFalse(is_valid)
        self.assertTrue(any("digit" in msg.lower() for msg in failed))
    
    def test_validate_missing_special(self):
        """Test validation detects missing special characters."""
        password = "TestPassword123"
        is_valid, failed = self.generator.validate_password(
            password,
            require_special=True
        )
        self.assertFalse(is_valid)
        self.assertTrue(any("special" in msg.lower() for msg in failed))
    
    def test_validate_minimum_length(self):
        """Test validation respects minimum length."""
        password = "Test123"
        is_valid, failed = self.generator.validate_password(
            password,
            min_length=12
        )
        self.assertFalse(is_valid)
        self.assertTrue(any("length" in msg.lower() for msg in failed))
    
    # Character Pool Tests
    def test_character_pool_uppercase(self):
        """Test character pool includes uppercase."""
        pool = self.generator.get_character_pool(use_uppercase=True)
        self.assertTrue(any(c in string.ascii_uppercase for c in pool))
    
    def test_character_pool_lowercase(self):
        """Test character pool includes lowercase."""
        pool = self.generator.get_character_pool(use_lowercase=True)
        self.assertTrue(any(c in string.ascii_lowercase for c in pool))
    
    def test_character_pool_digits(self):
        """Test character pool includes digits."""
        pool = self.generator.get_character_pool(use_digits=True)
        self.assertTrue(any(c in string.digits for c in pool))
    
    def test_character_pool_special(self):
        """Test character pool includes special characters."""
        pool = self.generator.get_character_pool(use_special=True)
        self.assertTrue(any(c in self.generator.special_chars for c in pool))
    
    def test_character_pool_excludes_ambiguous(self):
        """Test character pool excludes ambiguous characters."""
        pool = self.generator.get_character_pool(
            use_uppercase=True,
            use_lowercase=True,
            use_digits=True,
            exclude_ambiguous=True
        )
        for char in pool:
            self.assertNotIn(char, self.generator.ambiguous_chars)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error conditions."""
    
    def setUp(self):
        self.generator = PasswordGenerator()
    
    def test_minimum_length_password(self):
        """Test password generation with minimum length."""
        password = self.generator.generate_password(length=1)
        self.assertEqual(len(password), 1)
    
    def test_maximum_length_password(self):
        """Test password generation with large length."""
        password = self.generator.generate_password(length=1000)
        self.assertEqual(len(password), 1000)
    
    def test_only_one_character_type(self):
        """Test password with only one character type."""
        password = self.generator.generate_password(
            length=20,
            use_uppercase=True,
            use_lowercase=False,
            use_digits=False,
            use_special=False
        )
        self.assertEqual(len(password), 20)
        self.assertTrue(all(c in string.ascii_uppercase for c in password))


if __name__ == "__main__":
    unittest.main()
