"""Check the option defaults that our patches change."""

import os

from pip._internal.commands import create_command

# conda-build sets PIP_* variables, which would hide the built-in defaults.
for name in [name for name in os.environ if name.startswith("PIP_")]:
    del os.environ[name]
os.environ["PIP_CONFIG_FILE"] = os.devnull


def parse(command, *args):
    return create_command(command).parse_args(list(args))[0]


for command in ("install", "wheel", "download", "lock"):
    assert not parse(command).build_isolation, command
    assert parse(command, "--build-isolation").build_isolation, command
    assert not parse(command, "--no-build-isolation").build_isolation, command
    assert parse(command).disable_pip_version_check, command

os.environ["PIP_BUILD_ISOLATION"] = "1"
assert parse("install").build_isolation
del os.environ["PIP_BUILD_ISOLATION"]

os.environ["PIP_DISABLE_PIP_VERSION_CHECK"] = "0"
assert not parse("install").disable_pip_version_check
