from __future__ import annotations

import sys
import os
import shutil
import platform
import stat
from pathlib import Path
from typing import Any, TextIO
from datetime import datetime
from time import sleep
from collections.abc import Iterator


class System:
    """Utilities for inspecting and interacting with the operating system.

    Provides convenient access to Python runtime information, environment
    variables, filesystem operations, hardware details, process information,
    file descriptors and operating system utilities.

    Most methods wrap functionality from Python's standard library.
    """

    # PYTHON RUNTIME

    @staticmethod
    def python_version() -> Any:
        """Return the current Python version information.

        Returns:
            sys.version_info containing the Python version components.
        """
        return sys.version_info

    @staticmethod
    def python_version_string() -> str:
        """Return the full Python version string.

        Returns:
            A string containing the Python version and build information.
        """
        return sys.version

    @staticmethod
    def executable() -> str:
        """Return the path to the current Python interpreter.

        Returns:
            Absolute path to the Python executable.
        """
        return sys.executable

    @staticmethod
    def arguments() -> list[str]:
        """Return the command-line arguments passed to the program.

        Returns:
            A list containing the command-line arguments.
        """
        return sys.argv

    @staticmethod
    def platform() -> str:
        """Return the platform identifier for the current Python interpreter.

        Returns:
            Platform identifier, such as 'linux', 'win32' or 'darwin'.
        """
        return sys.platform

    @staticmethod
    def module_path() -> list[str]:
        """Return the paths Python searches when importing modules.

        Returns:
            A list of module search paths.
        """
        return sys.path

    @staticmethod
    def get_recursion_limit() -> int:
        """Return the current maximum recursion depth.

        Returns:
            The interpreter's recursion limit.
        """
        return sys.getrecursionlimit()

    @staticmethod
    def set_recursion_limit(limit: int) -> None:
        """Set the maximum recursion depth.

        Args:
            limit: New maximum recursion depth.

        Raises:
            ValueError: If the limit is too low.
        """
        sys.setrecursionlimit(limit)

    @staticmethod
    def get_size_of(item: Any) -> int:
        """Return the shallow memory size of an object.

        Args:
            item: Object to inspect.

        Returns:
            Approximate size of the object in bytes.

        Note:
            This does not include the memory occupied by referenced objects.
        """
        return sys.getsizeof(item)

    @staticmethod
    def modules() -> dict[str, Any]:
        """Return the dictionary of modules currently loaded by Python.

        Returns:
            Mapping of module names to their module objects.

        Note:
            This is the live sys.modules dictionary.
        """
        return sys.modules

    @staticmethod
    def exit(status: int | None = 0) -> None:
        """Exit the Python interpreter.

        Args:
            status: Exit status. Zero indicates successful termination.
        """
        sys.exit(status)

    @staticmethod
    def stdin() -> TextIO:
        """Return the standard input stream.

        Returns:
            The current sys.stdin stream.
        """
        return sys.stdin

    @staticmethod
    def stdout() -> TextIO:
        """Return the standard output stream.

        Returns:
            The current sys.stdout stream.
        """
        return sys.stdout

    @staticmethod
    def stderr() -> TextIO:
        """Return the standard error stream.

        Returns:
            The current sys.stderr stream.
        """
        return sys.stderr

    # ENVIRONMENT VARIABLES

    @staticmethod
    def environment() -> dict[str, str]:
        """Return a copy of the current environment variables.

        Returns:
            Dictionary containing environment variable names and values.
        """
        return dict(os.environ)

    @staticmethod
    def get_env(name: str) -> str | None:
        """Retrieve an environment variable.

        Args:
            name: Environment variable name.

        Returns:
            Variable value, or None if it does not exist.
        """
        return os.getenv(name)

    @staticmethod
    def set_env(name: str, value: str) -> None:
        """Set an environment variable for the current process.

        Args:
            name: Environment variable name.
            value: String value to assign.

        Raises:
            TypeError: If the name or value is not a string.
            ValueError: If the name is empty.
        """
        if not isinstance(name, str) or not isinstance(value, str):
            raise TypeError("Environment variable names and values must be strings")

        if not name:
            raise ValueError("Environment variable name cannot be empty")

        os.environ[name] = value

    @staticmethod
    def rm_env(name: str) -> str | None:
        """Remove an environment variable.

        Args:
            name: Environment variable name.

        Returns:
            Previous value, or None if the variable did not exist.
        """
        return os.environ.pop(name, None)

    # DIRECTORIES AND PATHS

    @staticmethod
    def cwd() -> str:
        """Return the current working directory.

        Returns:
            Absolute path to the current working directory.
        """
        return os.getcwd()

    @staticmethod
    def chdir(path: str | Path) -> None:
        """Change the current working directory.

        Args:
            path: Directory to switch to.

        Raises:
            FileNotFoundError: If the directory does not exist.
            NotADirectoryError: If the path is not a directory.
        """
        os.chdir(path)

    @staticmethod
    def home() -> str:
        """Return the current user's home directory.

        Returns:
            Expanded home directory path.
        """
        return os.path.expanduser("~")

    @staticmethod
    def listdir(path: str | Path = ".") -> list[str]:
        """List the contents of a directory.

        Args:
            path: Directory to inspect. Defaults to the current directory.

        Returns:
            Names of files and directories inside the specified directory.
        """
        return os.listdir(path)

    @staticmethod
    def exists(path: str | Path) -> bool:
        """Check whether a filesystem path exists.

        Args:
            path: Path to inspect.

        Returns:
            True if the path exists, otherwise False.
        """
        return os.path.exists(path)

    @staticmethod
    def is_file(path: str | Path) -> bool:
        """Check whether a path points to a file.

        Args:
            path: Path to inspect.

        Returns:
            True if the path is a regular file.
        """
        return os.path.isfile(path)

    @staticmethod
    def is_dir(path: str | Path) -> bool:
        """Check whether a path points to a directory.

        Args:
            path: Path to inspect.

        Returns:
            True if the path is a directory.
        """
        return os.path.isdir(path)

    @staticmethod
    def mkdir(path: str | Path) -> None:
        """Create a single directory.

        Args:
            path: Directory to create.

        Raises:
            FileExistsError: If the directory already exists.
            FileNotFoundError: If a parent directory is missing.
        """
        os.mkdir(path)

    @staticmethod
    def makedirs(path: str | Path) -> None:
        """Create directories recursively.

        Missing parent directories are created automatically.

        Args:
            path: Directory path to create.
        """
        os.makedirs(path, exist_ok=True)

    @staticmethod
    def remove(path: str | Path) -> None:
        """Delete a file.

        Args:
            path: File to delete.

        Raises:
            IsADirectoryError: If the path points to a directory.
        """
        os.remove(path)

    @staticmethod
    def rename(src: str | Path, dst: str | Path) -> None:
        """Rename or move a file or directory.

        Args:
            src: Existing source path.
            dst: New destination path.
        """
        os.rename(src, dst)

    # COMPUTER INFORMATION

    @staticmethod
    def cpu_count() -> int | None:
        """Return the number of logical CPUs.

        Returns:
            Number of logical CPUs, or None if unavailable.
        """
        return os.cpu_count()

    @staticmethod
    def getpid() -> int:
        """Return the current process ID.

        Returns:
            Process identifier of the running Python program.
        """
        return os.getpid()

    @staticmethod
    def getppid() -> int:
        """Return the parent process ID.

        Returns:
            Process identifier of the parent process.
        """
        return os.getppid()

    @staticmethod
    def hostname() -> str:
        """Return the computer's network name.

        Returns:
            Hostname of the current machine.
        """
        return platform.node()

    @staticmethod
    def username() -> str:
        """Return the current user's login name.

        Returns:
            Login name of the current user.
        """
        import getpass
        return getpass.getuser()

    @staticmethod
    def get_terminal_size() -> os.terminal_size:
        """Return the terminal width and height.

        Uses a fallback size when no terminal is available.

        Returns:
            Terminal dimensions containing columns and lines.
        """
        return shutil.get_terminal_size(fallback=(80, 24))

    # RANDOMNESS AND FILE INFORMATION

    @staticmethod
    def random_bytes(length: int) -> bytes:
        """Generate cryptographically secure random bytes.

        Args:
            length: Number of bytes to generate.

        Returns:
            Random bytes.

        Raises:
            ValueError: If length is negative.
        """
        if length < 0:
            raise ValueError("Length cannot be negative")

        return os.urandom(length)

    @staticmethod
    def get_load_average() -> tuple[float, float, float] | None:
        """Return system load averages over 1, 5 and 15 minutes.

        Returns:
            A tuple of load averages, or None if unsupported.

        Note:
            Load averages are not available on every operating system.
        """
        if not hasattr(os, "getloadavg"):
            return None

        return os.getloadavg()

    @staticmethod
    def get_file_size(path: str | Path) -> int:
        """Return the size of a file in bytes.

        Args:
            path: File to inspect.

        Returns:
            File size in bytes.
        """
        return os.path.getsize(path)

    @staticmethod
    def get_permissions(path: str | Path) -> int:
        """Return the permission bits of a file or directory.

        Args:
            path: Filesystem path to inspect.

        Returns:
            Permission bits, such as 0o644 or 0o755.
        """
        return stat.S_IMODE(os.stat(path).st_mode)

    @staticmethod
    def get_modified_time(path: str | Path) -> float:
        """Return the last modification timestamp of a file.

        Args:
            path: File or directory to inspect.

        Returns:
            Modification time as a Unix timestamp.
        """
        return os.path.getmtime(path)

    # ADVANCED UTILITIES

    @staticmethod
    def walk(path: str | Path) -> Iterator[tuple[str, list[str], list[str]]]:
        """Recursively traverse a directory tree.

        Args:
            path: Root directory to traverse.

        Yields:
            Tuples containing the current directory, subdirectories and files.
        """
        return os.walk(path)

    @staticmethod
    def disk_usage(path: str | Path) -> Any:
        """Retrieve disk space information.

        Args:
            path: Filesystem path on the disk to inspect.

        Returns:
            Named tuple containing total, used and free disk space in bytes.
        """
        return shutil.disk_usage(path)

    @staticmethod
    def which(command: str) -> str | None:
        """Locate an executable using the system PATH.

        Args:
            command: Executable name to search for.

        Returns:
            Executable path, or None if it cannot be found.
        """
        return shutil.which(command)

    # PATH UTILITIES

    @staticmethod
    def get_absolute_path(path: str | Path) -> str:
        """Return the absolute version of a path.

        Args:
            path: Path to convert.

        Returns:
            Absolute path.
        """
        return os.path.abspath(path)

    @staticmethod
    def get_real_path(path: str | Path) -> str:
        """Return the canonical version of a path.

        Symbolic links and relative path components are resolved.

        Args:
            path: Path to resolve.

        Returns:
            Canonical absolute path.
        """
        return os.path.realpath(path)

    @staticmethod
    def get_relative_path(path: str | Path, start: str | Path = ".") -> str:
        """Return the relative path from a starting directory.

        Args:
            path: Destination path.
            start: Starting directory. Defaults to the current directory.

        Returns:
            Relative path from start to path.
        """
        return os.path.relpath(path, start)

    @staticmethod
    def get_basename(path: str | Path) -> str:
        """Return the final component of a path.

        Args:
            path: Path to inspect.

        Returns:
            Final path component.
        """
        return os.path.basename(path)

    @staticmethod
    def get_dirname(path: str | Path) -> str:
        """Return the directory component of a path.

        Args:
            path: Path to inspect.

        Returns:
            Directory portion of the path.
        """
        return os.path.dirname(path)

    @staticmethod
    def split_path(path: str | Path) -> tuple[str, str]:
        """Split a path into its directory and filename components.

        Args:
            path: Path to split.

        Returns:
            Tuple containing directory and final path component.
        """
        return os.path.split(path)

    @staticmethod
    def join_path(*paths: str | Path) -> str:
        """Join multiple path components using the correct separator.

        Args:
            *paths: Path components to combine.

        Returns:
            Combined path.
        """
        return os.path.join(*(str(path) for path in paths))

    @staticmethod
    def get_extension(path: str | Path) -> tuple[str, str]:
        """Split a path into its filename and extension.

        Args:
            path: Path to inspect.

        Returns:
            Tuple containing the filename without extension and extension.
        """
        return os.path.splitext(path)

    @staticmethod
    def same_file(path1: str | Path, path2: str | Path) -> bool:
        """Check whether two paths refer to the same file.

        Args:
            path1: First path.
            path2: Second path.

        Returns:
            True if both paths identify the same file.
        """
        return os.path.samefile(path1, path2)

    @staticmethod
    def get_access(path: str | Path, mode: int) -> bool:
        """Check whether the current process has specified access to a path.

        Args:
            path: Filesystem path to inspect.
            mode: Access mode, such as os.R_OK, os.W_OK or os.X_OK.

        Returns:
            True if the requested access is permitted.
        """
        return os.access(path, mode)

    # OPERATING SYSTEM INFORMATION

    @staticmethod
    def get_system_name() -> str:
        """Return the operating system name.

        Returns:
            Operating system name, such as Linux, Windows or Darwin.
        """
        return platform.system()

    @staticmethod
    def get_system_release() -> str:
        """Return the operating system release.

        Returns:
            Operating system release information.
        """
        return platform.release()

    @staticmethod
    def get_system_version() -> str:
        """Return detailed operating system version information.

        Returns:
            Operating system version string.
        """
        return platform.version()

    @staticmethod
    def get_machine() -> str:
        """Return the machine hardware identifier.

        Returns:
            Machine type, such as x86_64 or aarch64.
        """
        return platform.machine()

    @staticmethod
    def get_processor() -> str:
        """Return the processor name where available.

        Returns:
            Processor description, which may be an empty string.
        """
        return platform.processor()

    @staticmethod
    def get_architecture() -> tuple[str, str]:
        """Return the executable's bit architecture and linkage information.

        Returns:
            Tuple containing the bit architecture and executable linkage.
        """
        return platform.architecture()

    # FILE DESCRIPTORS

    @staticmethod
    def open_fd(path: str | Path, flags: int, mode: int = 0o777) -> int:
        """Open a file and return its low-level file descriptor.

        Args:
            path: File path to open.
            flags: Flags controlling how the file is opened.
            mode: Permission bits used when creating a file.

        Returns:
            Integer file descriptor.

        Note:
            The caller is responsible for closing the descriptor.
        """
        return os.open(path, flags, mode)

    @staticmethod
    def close_fd(fd: int) -> None:
        """Close an open file descriptor.

        Args:
            fd: File descriptor to close.
        """
        os.close(fd)

    @staticmethod
    def read_fd(fd: int, length: int) -> bytes:
        """Read bytes from a file descriptor.

        Args:
            fd: Open file descriptor.
            length: Maximum number of bytes to read.

        Returns:
            Bytes read from the descriptor.
        """
        return os.read(fd, length)

    @staticmethod
    def write_fd(fd: int, data: bytes) -> int:
        """Write bytes to a file descriptor.

        Args:
            fd: Open file descriptor.
            data: Bytes to write.

        Returns:
            Number of bytes successfully written.
        """
        return os.write(fd, data)

    @staticmethod
    def duplicate_fd(fd: int) -> int:
        """Duplicate a file descriptor.

        Args:
            fd: Existing file descriptor.

        Returns:
            New file descriptor referring to the same resource.
        """
        return os.dup(fd)

    # OPERATING SYSTEM CONSTANTS

    @staticmethod
    def get_os_name() -> str:
        """Return the operating system family identifier.

        Returns:
            Operating system family, such as 'posix' or 'nt'.
        """
        return os.name

    @staticmethod
    def get_line_separator() -> str:
        """Return the operating system's line separator.

        Returns:
            Platform-specific line separator.
        """
        return os.linesep

    @staticmethod
    def get_path_separator() -> str:
        """Return the filesystem path separator.

        Returns:
            Platform-specific directory separator.
        """
        return os.sep

    @staticmethod
    def get_path_list_separator() -> str:
        """Return the separator used in PATH environment variables.

        Returns:
            Platform-specific PATH separator.
        """
        return os.pathsep

    @staticmethod
    def get_default_encoding() -> str | None:
        """Return the filesystem encoding used by Python.

        Returns:
            Filesystem encoding name.
        """
        return sys.getfilesystemencoding()

    # TIME UTILITIES

    @staticmethod
    def wait(time: float | int) -> None:
        """Pause execution for a specified number of seconds.

        Args:
            time: Duration to wait in seconds.

        Raises:
            ValueError: If the duration is negative.
        """
        if time < 0:
            raise ValueError("Wait duration cannot be negative")

        sleep(time)

    @staticmethod
    def get_time() -> datetime:
        """Return the current local date and time.

        Returns:
            Current local datetime as a datetime object.

        Note:
            The returned datetime is timezone-naive.
        """
        return datetime.now()