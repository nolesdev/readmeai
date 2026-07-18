from readmeai.generator.badges import BadgeGenerator

def test_badge_generator():
    bg = BadgeGenerator()
    assert 'License-MIT-blue.svg' in bg.get_license_badge('MIT')
