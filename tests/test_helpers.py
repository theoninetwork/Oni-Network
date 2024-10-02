import pytest
from oni.engine import OniEngine
from oni.models import OniVerdict


# verdict thresholds
def test_verdict_demon_lord():    assert OniEngine._verdict(95)  == OniVerdict.DEMON_LORD
def test_verdict_warlord():       assert OniEngine._verdict(80)  == OniVerdict.WARLORD
def test_verdict_guardian():      assert OniEngine._verdict(65)  == OniVerdict.GUARDIAN
def test_verdict_spirit():        assert OniEngine._verdict(50)  == OniVerdict.SPIRIT
def test_verdict_shadow():        assert OniEngine._verdict(25)  == OniVerdict.SHADOW
def test_verdict_void():          assert OniEngine._verdict(10)  == OniVerdict.VOID
def test_boundary_90():           assert OniEngine._verdict(90)  == OniVerdict.DEMON_LORD
def test_boundary_89():           assert OniEngine._verdict(89)  == OniVerdict.WARLORD
def test_boundary_75():           assert OniEngine._verdict(75)  == OniVerdict.WARLORD
def test_boundary_74():           assert OniEngine._verdict(74)  == OniVerdict.GUARDIAN
def test_boundary_60():           assert OniEngine._verdict(60)  == OniVerdict.GUARDIAN
def test_boundary_59():           assert OniEngine._verdict(59)  == OniVerdict.SPIRIT
def test_boundary_40():           assert OniEngine._verdict(40)  == OniVerdict.SPIRIT
def test_boundary_39():           assert OniEngine._verdict(39)  == OniVerdict.SHADOW
def test_boundary_20():           assert OniEngine._verdict(20)  == OniVerdict.SHADOW
def test_boundary_19():           assert OniEngine._verdict(19)  == OniVerdict.VOID
def test_boundary_0():            assert OniEngine._verdict(0)   == OniVerdict.VOID
def test_boundary_100():          assert OniEngine._verdict(100) == OniVerdict.DEMON_LORD

# oni_id
def test_oni_id_length():         assert len(OniEngine._oni_id("test")) == 8
def test_oni_id_uppercase():      assert OniEngine._oni_id("abc") == OniEngine._oni_id("abc").upper()
def test_oni_id_deterministic():  assert OniEngine._oni_id("X") == OniEngine._oni_id("X")
def test_oni_id_unique():         assert OniEngine._oni_id("AAA") != OniEngine._oni_id("BBB")
