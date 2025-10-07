"""Environment detector for auto-detecting installed 3D software."""

import platform
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

from src.models.config import SoftwareConfig, SoftwareType


@dataclass
class DetectedSoftware:
    """Detected software information."""

    software: SoftwareType
    install_path: Path
    version: str
    plugins: List[str]


class EnvironmentDetector:
    """
    Environment detector for auto-detecting installed 3D software.

    Features:
    - Multi-platform support (Windows, macOS, Linux)
    - Auto-detect Maya, 3ds Max, Blender, C4D, Unreal
    - Version detection
    - Plugin discovery
    """

    def __init__(self) -> None:
        """Initialize environment detector."""
        self.system = platform.system()

    def detect_all(self) -> List[DetectedSoftware]:
        """
        Detect all installed 3D software.

        Returns:
            List of detected software.
        """
        detected = []

        # Detect each software type
        if maya := self.detect_maya():
            detected.append(maya)

        if max_software := self.detect_max():
            detected.append(max_software)

        if blender := self.detect_blender():
            detected.append(blender)

        if c4d := self.detect_c4d():
            detected.append(c4d)

        if unreal := self.detect_unreal():
            detected.append(unreal)

        return detected

    def detect_maya(self) -> Optional[DetectedSoftware]:
        """
        Detect Autodesk Maya installation.

        Returns:
            Detected Maya info or None if not found.
        """
        search_paths = self._get_maya_search_paths()

        for path in search_paths:
            if path.exists():
                version = self._get_maya_version(path)
                if version:
                    plugins = self._get_maya_plugins(path)
                    return DetectedSoftware(
                        software=SoftwareType.MAYA,
                        install_path=path,
                        version=version,
                        plugins=plugins,
                    )

        return None

    def detect_max(self) -> Optional[DetectedSoftware]:
        """
        Detect Autodesk 3ds Max installation.

        Returns:
            Detected 3ds Max info or None if not found.
        """
        if self.system != "Windows":
            return None  # 3ds Max is Windows-only

        search_paths = self._get_max_search_paths()

        for path in search_paths:
            if path.exists():
                version = self._get_max_version(path)
                if version:
                    plugins = self._get_max_plugins(path)
                    return DetectedSoftware(
                        software=SoftwareType.MAX,
                        install_path=path,
                        version=version,
                        plugins=plugins,
                    )

        return None

    def detect_blender(self) -> Optional[DetectedSoftware]:
        """
        Detect Blender installation.

        Returns:
            Detected Blender info or None if not found.
        """
        search_paths = self._get_blender_search_paths()

        for path in search_paths:
            if path.exists():
                version = self._get_blender_version(path)
                if version:
                    plugins = self._get_blender_plugins(path)
                    return DetectedSoftware(
                        software=SoftwareType.BLENDER,
                        install_path=path,
                        version=version,
                        plugins=plugins,
                    )

        return None

    def detect_c4d(self) -> Optional[DetectedSoftware]:
        """
        Detect Cinema 4D installation.

        Returns:
            Detected C4D info or None if not found.
        """
        search_paths = self._get_c4d_search_paths()

        for path in search_paths:
            if path.exists():
                version = self._get_c4d_version(path)
                if version:
                    plugins = self._get_c4d_plugins(path)
                    return DetectedSoftware(
                        software=SoftwareType.C4D,
                        install_path=path,
                        version=version,
                        plugins=plugins,
                    )

        return None

    def detect_unreal(self) -> Optional[DetectedSoftware]:
        """
        Detect Unreal Engine installation.

        Returns:
            Detected Unreal info or None if not found.
        """
        search_paths = self._get_unreal_search_paths()

        for path in search_paths:
            if path.exists():
                version = self._get_unreal_version(path)
                if version:
                    plugins = self._get_unreal_plugins(path)
                    return DetectedSoftware(
                        software=SoftwareType.UNREAL,
                        install_path=path,
                        version=version,
                        plugins=plugins,
                    )

        return None

    def _get_maya_search_paths(self) -> List[Path]:
        """Get Maya search paths based on OS."""
        if self.system == "Windows":
            base = Path("C:/Program Files/Autodesk")
            return [base / f"Maya{year}" for year in range(2025, 2020, -1)]
        elif self.system == "Darwin":  # macOS
            base = Path("/Applications/Autodesk")
            return [base / f"maya{year}" for year in range(2025, 2020, -1)]
        else:  # Linux
            base = Path("/usr/autodesk")
            return [base / f"maya{year}" for year in range(2025, 2020, -1)]

    def _get_max_search_paths(self) -> List[Path]:
        """Get 3ds Max search paths."""
        base = Path("C:/Program Files/Autodesk")
        return [base / f"3ds Max {year}" for year in range(2025, 2020, -1)]

    def _get_blender_search_paths(self) -> List[Path]:
        """Get Blender search paths based on OS."""
        if self.system == "Windows":
            return [
                Path("C:/Program Files/Blender Foundation/Blender 4.0"),
                Path("C:/Program Files/Blender Foundation/Blender 3.6"),
            ]
        elif self.system == "Darwin":
            return [Path("/Applications/Blender.app")]
        else:
            return [Path("/usr/bin/blender"), Path("/opt/blender")]

    def _get_c4d_search_paths(self) -> List[Path]:
        """Get Cinema 4D search paths based on OS."""
        if self.system == "Windows":
            return [Path(f"C:/Program Files/Maxon Cinema 4D R{ver}") for ver in range(26, 20, -1)]
        elif self.system == "Darwin":
            return [Path("/Applications/Maxon Cinema 4D")]
        else:
            return []

    def _get_unreal_search_paths(self) -> List[Path]:
        """Get Unreal Engine search paths based on OS."""
        if self.system == "Windows":
            return [
                Path("C:/Program Files/Epic Games/UE_5.3"),
                Path("C:/Program Files/Epic Games/UE_5.2"),
            ]
        elif self.system == "Darwin":
            return [Path("/Users/Shared/Epic Games/UE_5.3")]
        else:
            return [Path("/opt/UnrealEngine")]

    def _get_maya_version(self, install_path: Path) -> Optional[str]:
        """Get Maya version from installation."""
        # Try to extract from path name
        name = install_path.name
        if "Maya" in name:
            version = name.replace("Maya", "").replace("maya", "")
            return version

        # Try to get from executable
        if self.system == "Windows":
            exe = install_path / "bin" / "maya.exe"
        else:
            exe = install_path / "bin" / "maya"

        if exe.exists():
            try:
                result = subprocess.run(
                    [str(exe), "-v"], capture_output=True, text=True, timeout=5
                )
                return result.stdout.strip()
            except:
                pass

        return None

    def _get_max_version(self, install_path: Path) -> Optional[str]:
        """Get 3ds Max version from installation."""
        name = install_path.name
        if "3ds Max" in name:
            return name.replace("3ds Max ", "")
        return None

    def _get_blender_version(self, install_path: Path) -> Optional[str]:
        """Get Blender version from installation."""
        if self.system == "Windows":
            exe = install_path / "blender.exe"
        elif self.system == "Darwin":
            exe = install_path / "Contents" / "MacOS" / "Blender"
        else:
            exe = install_path

        if exe.exists():
            try:
                result = subprocess.run(
                    [str(exe), "--version"], capture_output=True, text=True, timeout=5
                )
                # Parse version from output
                output = result.stdout.strip()
                if "Blender" in output:
                    return output.split()[1]
            except:
                pass

        return None

    def _get_c4d_version(self, install_path: Path) -> Optional[str]:
        """Get Cinema 4D version from installation."""
        name = install_path.name
        if "R" in name:
            return name.split("R")[-1]
        return None

    def _get_unreal_version(self, install_path: Path) -> Optional[str]:
        """Get Unreal Engine version from installation."""
        name = install_path.name
        if "UE_" in name:
            return name.replace("UE_", "")
        return None

    def _get_maya_plugins(self, install_path: Path) -> List[str]:
        """Get installed Maya plugins."""
        plugins = []
        plugin_paths = [
            install_path / "plug-ins",
            Path.home() / "Documents" / "maya" / "plug-ins",
        ]

        for plugin_path in plugin_paths:
            if plugin_path.exists():
                for plugin_file in plugin_path.glob("*.mll"):
                    plugins.append(plugin_file.stem)
                for plugin_file in plugin_path.glob("*.py"):
                    plugins.append(plugin_file.stem)

        return plugins

    def _get_max_plugins(self, install_path: Path) -> List[str]:
        """Get installed 3ds Max plugins."""
        plugins = []
        plugin_path = install_path / "plugins"

        if plugin_path.exists():
            for plugin_file in plugin_path.glob("*.dlu"):
                plugins.append(plugin_file.stem)

        return plugins

    def _get_blender_plugins(self, install_path: Path) -> List[str]:
        """Get installed Blender addons."""
        plugins = []
        addon_paths = [
            install_path / "scripts" / "addons",
            Path.home() / ".config" / "blender" / "scripts" / "addons",
        ]

        for addon_path in addon_paths:
            if addon_path.exists():
                for addon_dir in addon_path.iterdir():
                    if addon_dir.is_dir() and (addon_dir / "__init__.py").exists():
                        plugins.append(addon_dir.name)

        return plugins

    def _get_c4d_plugins(self, install_path: Path) -> List[str]:
        """Get installed Cinema 4D plugins."""
        plugins = []
        plugin_path = install_path / "plugins"

        if plugin_path.exists():
            for plugin_dir in plugin_path.iterdir():
                if plugin_dir.is_dir():
                    plugins.append(plugin_dir.name)

        return plugins

    def _get_unreal_plugins(self, install_path: Path) -> List[str]:
        """Get installed Unreal Engine plugins."""
        plugins = []
        plugin_path = install_path / "Engine" / "Plugins"

        if plugin_path.exists():
            for plugin_dir in plugin_path.iterdir():
                if plugin_dir.is_dir():
                    plugins.append(plugin_dir.name)

        return plugins
