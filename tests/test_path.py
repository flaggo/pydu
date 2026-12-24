import os
import pytest
from pydu.platform import WINDOWS
from pydu.path import cd, is_super_path, normjoin, filename, fileext


def test_cd(tmpdir):
    path = str(tmpdir)
    cwd = os.getcwd()
    with cd(path):
        assert os.getcwd() == path
    assert os.getcwd() == cwd


def test_cd_restores_path_after_error(tmpdir):
    cwd = os.getcwd()
    with pytest.raises(ValueError):
        with cd(str(tmpdir)):
            raise ValueError
    assert os.getcwd() == cwd


class TestIsSupoerPath:
    def test_is_super_path_general(self):
        assert is_super_path('/aa/bb/cc', '/aa/bb/cc')
        assert is_super_path('/aa/bb', '/aa/bb/cc')
        assert is_super_path('/aa', '/aa/bb/cc')
        assert is_super_path('/', '/aa/bb/cc')
        assert is_super_path('/', '/')
        assert not is_super_path('/a', '/aa/bb/cc')

    @pytest.mark.skipif(not WINDOWS, reason='Not support on none-windows')
    def test_is_super_path_win(self):
        assert is_super_path('c:/aa/bb', 'c:/aa/bb\\cc')
        assert is_super_path('c:/aa/bb', 'c:/aa\\bb/cc')
        assert is_super_path('c:/aa\\bb', 'c:\\aa/bb/cc')
        assert is_super_path('c:/', 'c:\\')


def test_normjoin():
    if WINDOWS:
        assert normjoin('C:\\', 'b') == 'C:\\b'
        assert normjoin('C:\\', '\\b') == 'C:\\b'
        assert normjoin('C:\\a', '\\b') == 'C:\\b'
        assert normjoin('C:\\a', '..\\b') == 'C:\\b'
    else:
        assert normjoin('/a', 'b') == '/a/b'
        assert normjoin('/a', '/b') == '/b'
        assert normjoin('/a', '../b') == '/b'


def test_filename():
    assert filename('/foo/bar') == 'bar'
    assert filename('/foo/bar.ext') == 'bar'
    assert filename('/foo/bar.more.ext') == 'bar.more'


def test_fileext():
    assert fileext('/foo/bar') == ''
    assert fileext('/foo/bar.ext') == '.ext'
    assert fileext('/foo/bar.more.ext') == '.ext'
