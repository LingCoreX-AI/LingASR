"""MIT. Replace SDK-managed directories while preserving unrelated project files."""
from pathlib import Path
import os
import shutil
import tempfile


def install_payload(sdk, destination):
    sdk, destination = Path(sdk), Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    managed = tuple(name for name in ('components/lingasr', 'components/lingtts', 'assets/asr', 'assets/tts') if (sdk / name).is_dir())
    with tempfile.TemporaryDirectory(prefix='.lingasr-install-', dir=destination) as temporary:
        stage = Path(temporary)
        for name in managed:
            target = destination / name
            if target.is_symlink():
                raise ValueError('Managed directory must not be a symlink: ' + name)
            shutil.copytree(sdk / name, stage / 'new' / name)
        changed = []
        try:
            for name in managed:
                target = destination / name
                target.parent.mkdir(parents=True, exist_ok=True)
                backup = stage / 'old' / name
                if target.exists():
                    backup.parent.mkdir(parents=True, exist_ok=True)
                    os.replace(target, backup)
                changed.append((name, backup.exists()))
                os.replace(stage / 'new' / name, target)
        except BaseException:
            for name, had_previous in reversed(changed):
                target = destination / name
                if target.exists():
                    shutil.rmtree(target)
                if had_previous:
                    os.replace(stage / 'old' / name, target)
            raise
    # Only these packages' legal notices are installed; unrelated notices stay.
    shutil.copytree(sdk / 'licenses', destination / 'licenses', dirs_exist_ok=True)
