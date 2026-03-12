from unittest.mock import Mock

from kiwi.bootloader.install.zipl import BootLoaderInstallZipl


class TestBootLoaderInstallZipl:
    def setup(self):
        self.bootloader = BootLoaderInstallZipl(
            'root_dir', Mock()
        )

    def setup_method(self, cls):
        self.setup()

    def test_install_required(self):
        assert self.bootloader.install_required() is False

    def test_install(self):
        self.bootloader.install()

    def test_secure_boot_install(self):
        self.bootloader.secure_boot_install()
