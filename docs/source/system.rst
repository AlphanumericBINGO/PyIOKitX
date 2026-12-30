
System Tutorial
===============

Welcome to the PyIOKitX System tutorial!

The ``System`` class provides a collection of utilities for inspecting
and interacting with the operating system.

It brings together functionality from Python's standard library,
making it easier to access information about the Python runtime,
environment variables, filesystem, hardware, processes and operating
system configuration.

Throughout this tutorial, you will learn how to:

* Inspect the Python runtime.
* Access environment variables.
* Work with directories and filesystem paths.
* Retrieve computer and operating system information.
* Inspect files and permissions.
* Generate random bytes.
* Explore disk usage and executable locations.
* Work with low-level file descriptors.
* Access operating system constants.
* Perform basic time operations.

.. contents::
   :local:
   :depth: 2


Installation and Setup
----------------------

Install PyIOKitX:

.. code-block:: bash

   pip install pyiokitx

Import the ``System`` class:

.. code-block:: python

   from pyiokit import System

The methods in ``System`` are static methods, so you do not need to
create an instance.

You can call them directly:

.. code-block:: python

   print(System.python_version())
   print(System.cwd())
   print(System.hostname())


1. Python Runtime Information
------------------------------

The ``System`` class provides methods for inspecting the Python
interpreter currently running your program.

Python Version
~~~~~~~~~~~~~~

Use ``python_version()`` to retrieve the structured Python version.

.. code-block:: python

   version = System.python_version()

   print(version)

The returned value is ``sys.version_info``, which contains:

* ``major`` - Major version number.
* ``minor`` - Minor version number.
* ``micro`` - Micro version number.
* ``releaselevel`` - Release stage.
* ``serial`` - Release serial number.

You can access individual components:

.. code-block:: python

   version = System.python_version()

   print("Major:", version.major)
   print("Minor:", version.minor)
   print("Micro:", version.micro)

Python Version String
~~~~~~~~~~~~~~~~~~~~~

Use ``python_version_string()`` to retrieve the full Python version
and build information.

.. code-block:: python

   print(System.python_version_string())

Python Executable
~~~~~~~~~~~~~~~~~

The ``executable()`` method returns the path to the Python interpreter.

.. code-block:: python

   print(System.executable())

This is particularly useful when working with virtual environments,
as it allows you to check which Python installation is running.

Command-Line Arguments
~~~~~~~~~~~~~~~~~~~~~~

Use ``arguments()`` to retrieve the arguments passed to your program.

.. code-block:: python

   arguments = System.arguments()

   print(arguments)

For example, running:

.. code-block:: bash

   python app.py hello 123

Will typically produce:

.. code-block:: python

   ['app.py', 'hello', '123']

The first item is the script name, followed by the supplied arguments.

Platform Identifier
~~~~~~~~~~~~~~~~~~~

Use ``platform()`` to retrieve the platform identifier used by Python.

.. code-block:: python

   print(System.platform())

Common values include:

* ``linux``
* ``win32``
* ``darwin``

Python Module Search Paths
~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``module_path()`` method returns the locations Python searches
when importing modules.

.. code-block:: python

   for path in System.module_path():
       print(path)

These paths are equivalent to ``sys.path``.

Recursion Limit
~~~~~~~~~~~~~~~

Python limits the maximum depth of recursive function calls.

Use ``get_recursion_limit()`` to inspect the current limit.

.. code-block:: python

   print(System.get_recursion_limit())

You can change it using ``set_recursion_limit()``.

.. code-block:: python

   System.set_recursion_limit(2000)

   print(System.get_recursion_limit())

.. warning::

   Increasing the recursion limit does not make recursive programs
   automatically safer. Setting it excessively high can cause
   interpreter or stack problems.

Object Memory Size
~~~~~~~~~~~~~~~~~~

Use ``get_size_of()`` to retrieve the shallow memory size of an object.

.. code-block:: python

   values = [1, 2, 3, 4, 5]

   print(System.get_size_of(values))

The result is measured in bytes.

.. note::

   This only measures the object itself. It does not include the
   memory occupied by objects referenced by it.

Loaded Modules
~~~~~~~~~~~~~~

The ``modules()`` method returns the dictionary of modules currently
loaded by Python.

.. code-block:: python

   modules = System.modules()

   for name in modules:
       print(name)

.. note::

   This returns the live ``sys.modules`` dictionary. Modifying it
   can affect Python's import system.

Exiting Python
~~~~~~~~~~~~~

Use ``exit()`` to terminate the Python interpreter.

.. code-block:: python

   System.exit()

You can also provide an exit status.

.. code-block:: python

   System.exit(0)

A status of ``0`` normally indicates successful termination.

Standard Streams
~~~~~~~~~~~~~~~~

Python provides three standard streams:

* Standard input.
* Standard output.
* Standard error.

PyIOKitX provides methods for accessing each one.

.. code-block:: python

   stdin = System.stdin()
   stdout = System.stdout()
   stderr = System.stderr()

For example, you can write directly to standard output:

.. code-block:: python

   System.stdout().write("Hello from stdout!\n")
   System.stderr().write("Example error message.\n")

These methods return the current stream objects.


2. Environment Variables
-------------------------

Environment variables store configuration information that programs
can access while running.

The ``System`` class provides several methods for working with them.

Retrieving All Environment Variables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``environment()`` to retrieve a copy of the current environment.

.. code-block:: python

   variables = System.environment()

   for name, value in variables.items():
       print(f"{name}: {value}")

.. warning::

   Environment variables can contain sensitive information, such as
   API keys and access tokens. Avoid printing or sharing them publicly.

Getting an Environment Variable
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``get_env()`` to retrieve an individual variable.

.. code-block:: python

   username = System.get_env("USER")

   print(username)

If the variable does not exist, the method returns ``None``.

You can also provide a fallback value:

.. code-block:: python

   username = System.get_env("USER") or "Unknown"

Setting Environment Variables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``set_env()`` to create or update an environment variable.

.. code-block:: python

   System.set_env("APP_NAME", "PyIOKitX")

   print(System.get_env("APP_NAME"))

Both the variable name and value must be strings.

Removing Environment Variables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``rm_env()`` to remove an environment variable.

.. code-block:: python

   previous = System.rm_env("APP_NAME")

   print(previous)

The method returns the previous value, or ``None`` if the variable
did not exist.

.. note::

   Environment changes made through these methods affect the current
   process and its subsequently started child processes. They do not
   permanently change your operating system's environment configuration.


3. Directories and Filesystem Operations
-----------------------------------------

The ``System`` class includes utilities for inspecting and modifying
the filesystem.

Current Working Directory
~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``cwd()`` to retrieve the current working directory.

.. code-block:: python

   print(System.cwd())

The current working directory is where relative filesystem paths
are normally resolved.

Changing Directories
~~~~~~~~~~~~~~~~~~~~

Use ``chdir()`` to change the current working directory.

.. code-block:: python

   System.chdir("/home/user/Documents")

   print(System.cwd())

The supplied path must refer to an existing directory.

Home Directory
~~~~~~~~~~~~~~

Use ``home()`` to retrieve the current user's home directory.

.. code-block:: python

   print(System.home())

This uses Python's home-directory expansion.

Listing Directory Contents
~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``listdir()`` to list the contents of a directory.

.. code-block:: python

   contents = System.listdir()

   for item in contents:
       print(item)

You can also provide a specific directory:

.. code-block:: python

   contents = System.listdir("/home/user/Documents")

Checking Paths
~~~~~~~~~~~~~~

The following methods help determine what a filesystem path
represents.

``exists()`` checks whether a path exists:

.. code-block:: python

   print(System.exists("example.txt"))

``is_file()`` checks whether the path points to a file:

.. code-block:: python

   print(System.is_file("example.txt"))

``is_dir()`` checks whether the path points to a directory:

.. code-block:: python

   print(System.is_dir("Documents"))

Creating Directories
~~~~~~~~~~~~~~~~~~~~

Use ``mkdir()`` to create a single directory.

.. code-block:: python

   System.mkdir("new_folder")

The parent directory must already exist, and the destination
must not already exist.

For nested directories, use ``makedirs()``.

.. code-block:: python

   System.makedirs("projects/pyiokitx/docs")

Missing parent directories are created automatically.

Removing Files
~~~~~~~~~~~~~~

Use ``remove()`` to delete a file.

.. code-block:: python

   System.remove("temporary.txt")

This method removes files, not directories.

Renaming and Moving
~~~~~~~~~~~~~~~~~~~

Use ``rename()`` to rename or move a file or directory.

.. code-block:: python

   System.rename(
       "old_name.txt",
       "new_name.txt"
   )

The destination can also refer to a different directory.

.. code-block:: python

   System.rename(
       "report.txt",
       "archive/report.txt"
   )

.. warning::

   Filesystem operations can permanently change or remove data.
   Check paths carefully before using methods that modify files
   or directories.


4. Computer Information
------------------------

The ``System`` class provides methods for retrieving information
about the computer running your program.

CPU Count
~~~~~~~~~

Use ``cpu_count()`` to retrieve the number of logical CPUs.

.. code-block:: python

   print(System.cpu_count())

The result may be ``None`` if the information is unavailable.

Process IDs
~~~~~~~~~~~

Every running process has a process identifier.

Use ``getpid()`` to retrieve the current process ID.

.. code-block:: python

   print(System.getpid())

Use ``getppid()`` to retrieve the parent process ID.

.. code-block:: python

   print(System.getppid())

Hostname
~~~~~~~~

Use ``hostname()`` to retrieve the computer's network name.

.. code-block:: python

   print(System.hostname())

Username
~~~~~~~~

Use ``username()`` to retrieve the current login name.

.. code-block:: python

   print(System.username())

Terminal Size
~~~~~~~~~~~~~

Use ``get_terminal_size()`` to retrieve the terminal dimensions.

.. code-block:: python

   size = System.get_terminal_size()

   print("Columns:", size.columns)
   print("Lines:", size.lines)

If terminal dimensions cannot be detected, the method uses
a fallback size of 80 columns and 24 lines.


5. Randomness and File Information
-----------------------------------

Generating Random Bytes
~~~~~~~~~~~~~~~~~~~~~~~

The ``random_bytes()`` method generates cryptographically secure
random bytes using Python's operating system interface.

.. code-block:: python

   data = System.random_bytes(16)

   print(data)

The argument determines how many bytes are generated.

For example:

.. code-block:: python

   random_data = System.random_bytes(32)

.. note::

   The method returns bytes, not a formatted string. The output
   will normally differ each time it is called.

System Load Average
~~~~~~~~~~~~~~~~~~~

Use ``get_load_average()`` to retrieve the system load averages
over three periods:

* 1 minute.
* 5 minutes.
* 15 minutes.

.. code-block:: python

   load = System.get_load_average()

   if load is not None:
       one, five, fifteen = load

       print("1 minute:", one)
       print("5 minutes:", five)
       print("15 minutes:", fifteen)
   else:
       print("Load averages are unavailable.")

.. note::

   Load averages are not supported on every operating system.

File Size
~~~~~~~~~

Use ``get_file_size()`` to retrieve the size of a file in bytes.

.. code-block:: python

   size = System.get_file_size("example.txt")

   print(f"File size: {size} bytes")

File Permissions
~~~~~~~~~~~~~~~~

Use ``get_permissions()`` to retrieve the permission bits of a
file or directory.

.. code-block:: python

   permissions = System.get_permissions("example.txt")

   print(oct(permissions))

The result is an integer that can be displayed in octal notation.

For example:

.. code-block:: text

   0o644

Modification Time
~~~~~~~~~~~~~~~~~

Use ``get_modified_time()`` to retrieve the last modification time
as a Unix timestamp.

.. code-block:: python

   timestamp = System.get_modified_time("example.txt")

   print(timestamp)

You can convert it into a readable date:

.. code-block:: python

   from datetime import datetime

   timestamp = System.get_modified_time("example.txt")

   modified = datetime.fromtimestamp(timestamp)

   print(modified)


6. Directory Traversal
-----------------------

The ``walk()`` method recursively traverses a directory tree.

It uses Python's ``os.walk()`` and returns an iterator containing:

* The current directory.
* A list of subdirectories.
* A list of files.

Basic Usage
~~~~~~~~~~~

.. code-block:: python

   for root, directories, files in System.walk("."):
       print("Directory:", root)

       print("Subdirectories:", directories)
       print("Files:", files)

Finding Files
~~~~~~~~~~~~~

You can use ``walk()`` to search for files with a particular
extension.

.. code-block:: python

   for root, directories, files in System.walk("."):
       for filename in files:
           if filename.endswith(".py"):
               print(System.join_path(root, filename))

This example displays Python files throughout the directory tree.

.. note::

   Directory traversal can take time when used on large directory
   structures.


7. Disk and Executable Utilities
---------------------------------

Disk Usage
~~~~~~~~~~

Use ``disk_usage()`` to retrieve disk space information.

.. code-block:: python

   usage = System.disk_usage(".")

   print("Total:", usage.total)
   print("Used:", usage.used)
   print("Free:", usage.free)

The returned values are measured in bytes.

You can convert them into gigabytes:

.. code-block:: python

   usage = System.disk_usage(".")

   total_gb = usage.total / (1024 ** 3)
   used_gb = usage.used / (1024 ** 3)
   free_gb = usage.free / (1024 ** 3)

   print(f"Total: {total_gb:.2f} GB")
   print(f"Used: {used_gb:.2f} GB")
   print(f"Free: {free_gb:.2f} GB")

Locating Executables
~~~~~~~~~~~~~~~~~~~~

Use ``which()`` to locate an executable using the system ``PATH``.

.. code-block:: python

   python_path = System.which("python")

   print(python_path)

You can also check for other commands:

.. code-block:: python

   for command in ["python", "git", "code"]:
       location = System.which(command)

       if location:
           print(f"{command}: {location}")
       else:
           print(f"{command}: Not found")

The method returns ``None`` if the executable cannot be located.


8. Path Utilities
------------------

The ``System`` class provides several methods for working with
filesystem paths.

Absolute Paths
~~~~~~~~~~~~~~

Use ``get_absolute_path()`` to convert a path into an absolute path.

.. code-block:: python

   print(System.get_absolute_path("example.txt"))

Real Paths
~~~~~~~~~~

Use ``get_real_path()`` to retrieve the canonical path.

This resolves symbolic links and relative path components.

.. code-block:: python

   print(System.get_real_path("example.txt"))

Relative Paths
~~~~~~~~~~~~~~

Use ``get_relative_path()`` to calculate a path relative to
another directory.

.. code-block:: python

   relative = System.get_relative_path(
       "/home/user/Documents/project/file.txt",
       "/home/user/Documents"
   )

   print(relative)

The starting directory defaults to the current working directory.

Basename and Directory Name
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``get_basename()`` to retrieve the final component of a path.

.. code-block:: python

   print(System.get_basename("/home/user/project/main.py"))

Use ``get_dirname()`` to retrieve its directory component.

.. code-block:: python

   print(System.get_dirname("/home/user/project/main.py"))

Splitting Paths
~~~~~~~~~~~~~~

Use ``split_path()`` to split a path into its directory and
final component.

.. code-block:: python

   directory, filename = System.split_path(
       "/home/user/project/main.py"
   )

   print(directory)
   print(filename)

Joining Paths
~~~~~~~~~~~~~

Use ``join_path()`` to combine multiple path components.

.. code-block:: python

   path = System.join_path(
       "home",
       "user",
       "Documents",
       "project"
   )

   print(path)

The correct platform-specific separator is used.

File Extensions
~~~~~~~~~~~~~~

Use ``get_extension()`` to split a filename into its name and
extension.

.. code-block:: python

   name, extension = System.get_extension("main.py")

   print("Name:", name)
   print("Extension:", extension)

For this example, the extension is ``.py``.

Comparing Files
~~~~~~~~~~~~~~~

Use ``same_file()`` to check whether two paths refer to the
same filesystem object.

.. code-block:: python

   result = System.same_file(
       "example.txt",
       "copy.txt"
   )

   print(result)

Both paths must exist for the comparison to be performed.

Checking Access Permissions
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``get_access()`` to check whether the current process has
a particular type of access to a path.

It accepts access constants from the ``os`` module.

.. code-block:: python

   import os

   path = "example.txt"

   print("Readable:", System.get_access(path, os.R_OK))
   print("Writable:", System.get_access(path, os.W_OK))
   print("Executable:", System.get_access(path, os.X_OK))

Common access modes include:

* ``os.R_OK`` - Read access.
* ``os.W_OK`` - Write access.
* ``os.X_OK`` - Execute access.
* ``os.F_OK`` - Check whether the path exists.

.. note::

   Access checks can become outdated if permissions or the filesystem
   change after the check. They should not replace proper error
   handling when opening or modifying files.


9. Operating System Information
--------------------------------

The ``System`` class provides methods for identifying the operating
system and its hardware architecture.

Operating System Name
~~~~~~~~~~~~~~~~~~~~

Use ``get_system_name()`` to retrieve the operating system name.

.. code-block:: python

   print(System.get_system_name())

Examples include:

* Linux
* Windows
* Darwin

Operating System Release
~~~~~~~~~~~~~~~~~~~~~~~~

Use ``get_system_release()`` to retrieve the operating system release.

.. code-block:: python

   print(System.get_system_release())

Operating System Version
~~~~~~~~~~~~~~~~~~~~~~~~

Use ``get_system_version()`` to retrieve detailed operating system
version information.

.. code-block:: python

   print(System.get_system_version())

Machine Architecture
~~~~~~~~~~~~~~~~~~~~

Use ``get_machine()`` to retrieve the machine hardware identifier.

.. code-block:: python

   print(System.get_machine())

Examples include:

* ``x86_64``
* ``aarch64``
* ``AMD64``

Processor Information
~~~~~~~~~~~~~~~~~~~~~

Use ``get_processor()`` to retrieve the processor description
where available.

.. code-block:: python

   print(System.get_processor())

The returned value may be an empty string if the information
is unavailable.

Executable Architecture
~~~~~~~~~~~~~~~~~~~~~~~

Use ``get_architecture()`` to retrieve information about the
Python executable's architecture and linkage.

.. code-block:: python

   architecture = System.get_architecture()

   print("Bits:", architecture[0])
   print("Linkage:", architecture[1])

The result is a tuple containing the bit architecture and
executable linkage information.


10. File Descriptors
---------------------

File descriptors are low-level integer handles used by the operating
system to identify open files and other resources.

The ``System`` class provides methods for working directly with
file descriptors.

.. note::

   File descriptor operations are lower-level than normal Python
   file handling. Always close descriptors when you have finished
   using them.

Opening a File Descriptor
~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``open_fd()`` to open a file and retrieve its file descriptor.

.. code-block:: python

   import os

   fd = System.open_fd(
       "example.txt",
       os.O_RDONLY
   )

   try:
       print("Descriptor:", fd)
   finally:
       System.close_fd(fd)

The ``flags`` argument determines how the file is opened.

For example:

* ``os.O_RDONLY`` - Open for reading.
* ``os.O_WRONLY`` - Open for writing.
* ``os.O_RDWR`` - Open for reading and writing.

Reading from a Descriptor
~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``read_fd()`` to read bytes from an open descriptor.

.. code-block:: python

   import os

   fd = System.open_fd("example.txt", os.O_RDONLY)

   try:
       data = System.read_fd(fd, 1024)
       print(data)
   finally:
       System.close_fd(fd)

The method returns bytes, so text may need to be decoded.

.. code-block:: python

   text = data.decode("utf-8")

Writing to a Descriptor
~~~~~~~~~~~~~~~~~~~~~~~

Use ``write_fd()`` to write bytes to an open descriptor.

.. code-block:: python

   import os

   fd = System.open_fd(
       "output.txt",
       os.O_WRONLY | os.O_CREAT | os.O_TRUNC
   )

   try:
       System.write_fd(fd, b"Hello from PyIOKitX!")
   finally:
       System.close_fd(fd)

The method returns the number of bytes written.

Duplicating Descriptors
~~~~~~~~~~~~~~~~~~~~~~~

Use ``duplicate_fd()`` to duplicate an existing file descriptor.

.. code-block:: python

   import os

   fd = System.open_fd("example.txt", os.O_RDONLY)

   duplicate = System.duplicate_fd(fd)

   try:
       print(System.read_fd(duplicate, 100))
   finally:
       System.close_fd(duplicate)
       System.close_fd(fd)

Closing Descriptors
~~~~~~~~~~~~~~~~~~~

Use ``close_fd()`` to close an open descriptor.

.. code-block:: python

   fd = System.open_fd("example.txt", os.O_RDONLY)

   System.close_fd(fd)

Closing descriptors prevents unnecessary resource usage.

.. warning::

   Do not use a descriptor after it has been closed. Also, remember
   that a single call to ``write_fd()`` is not guaranteed to write
   every byte supplied, so check its return value when writing
   larger amounts of data.


11. Operating System Constants
-------------------------------

Operating systems use different conventions for paths, filenames
and environment variables.

The ``System`` class provides methods for retrieving common
platform-specific constants.

Operating System Family
~~~~~~~~~~~~~~~~~~~~~~

Use ``get_os_name()`` to retrieve the operating system family.

.. code-block:: python

   print(System.get_os_name())

Common values include:

* ``posix`` - Unix-like operating systems, including Linux and macOS.
* ``nt`` - Windows.

Line Separator
~~~~~~~~~~~~~~

Use ``get_line_separator()`` to retrieve the platform-specific
line separator.

.. code-block:: python

   print(repr(System.get_line_separator()))

Path Separator
~~~~~~~~~~~~~~

Use ``get_path_separator()`` to retrieve the directory separator.

.. code-block:: python

   print(System.get_path_separator())

PATH List Separator
~~~~~~~~~~~~~~~~~~~

Use ``get_path_list_separator()`` to retrieve the separator used
between entries in the ``PATH`` environment variable.

.. code-block:: python

   print(System.get_path_list_separator())

Filesystem Encoding
~~~~~~~~~~~~~~~~~~~

Use ``get_default_encoding()`` to retrieve Python's filesystem
encoding.

.. code-block:: python

   print(System.get_default_encoding())

These methods are useful when writing applications that need
to support multiple operating systems.


12. Time Utilities
-------------------

The ``System`` class includes two simple time-related methods.

Waiting
~~~~~~~

Use ``wait()`` to pause execution for a specified number of seconds.

.. code-block:: python

   System.wait(2)

This pauses the program for approximately two seconds.

You can also use decimal values:

.. code-block:: python

   System.wait(0.5)

Negative durations raise ``ValueError``.

Current Date and Time
~~~~~~~~~~~~~~~~~~~~~

Use ``get_time()`` to retrieve the current local date and time.

.. code-block:: python

   current_time = System.get_time()

   print(current_time)

The method returns a Python ``datetime`` object.

You can format the result using ``strftime()``.

.. code-block:: python

   current_time = System.get_time()

   formatted = current_time.strftime(
       "%Y-%m-%d %H:%M:%S"
   )

   print(formatted)

.. note::

   The returned datetime is timezone-naive and represents local time.


13. Building a System Information Dashboard
--------------------------------------------

Now combine several methods to build a simple system information
dashboard.

This example uses ``System`` to retrieve information and ``Printer``
to display it in a structured format.

.. code-block:: python

   from pyiokit import System, Printer, Color

   printer = Printer()

   printer.banner(
       "SYSTEM INFORMATION",
       styles=(Color("white"), "bold"),
       background=Color("#9B5DE5")
   )

   printer.divider("PYTHON RUNTIME")

   version = System.python_version()

   python_data = [
       ["Version", System.python_version_string()],
       ["Executable", System.executable()],
       ["Major", str(version.major)],
       ["Minor", str(version.minor)],
       ["Micro", str(version.micro)],
       ["Platform", System.platform()]
   ]

   printer.table(
       python_data,
       headers=["Property", "Value"],
       title="Python Information"
   )

   printer.divider("COMPUTER INFORMATION")

   computer_data = [
       ["Hostname", System.hostname()],
       ["Username", System.username()],
       ["CPU Count", str(System.cpu_count())],
       ["Machine", System.get_machine()],
       ["Processor", System.get_processor()],
       ["Operating System", System.get_system_name()],
       ["Release", System.get_system_release()]
   ]

   printer.table(
       computer_data,
       headers=["Property", "Value"],
       title="Computer Information"
   )

   printer.divider("FILESYSTEM")

   disk = System.disk_usage(".")

   disk_data = [
       ["Total", f"{disk.total / (1024 ** 3):.2f} GB"],
       ["Used", f"{disk.used / (1024 ** 3):.2f} GB"],
       ["Free", f"{disk.free / (1024 ** 3):.2f} GB"],
       ["Working Directory", System.cwd()],
       ["Home Directory", System.home()]
   ]

   printer.table(
       disk_data,
       headers=["Property", "Value"],
       title="Filesystem Information"
   )

   printer.status.success("System information collected.")


14. Practice Challenges
------------------------

Try completing these challenges to develop your understanding
of the ``System`` class.

Beginner
~~~~~~~~

1. Display the current Python version.
2. Print the current working directory.
3. Retrieve the current username and hostname.
4. Display the current operating system.
5. Retrieve and display the terminal dimensions.

Intermediate
~~~~~~~~~~~~

1. Create a directory and check whether it exists.
2. Retrieve an environment variable and provide a fallback value.
3. Display the size and modification time of a file.
4. Find all Python files inside a directory using ``walk()``.
5. Display total, used and free disk space.
6. Check whether a command exists using ``which()``.
7. Build a table containing computer information.

Advanced
~~~~~~~~

1. Build a cross-platform system information dashboard.
2. Create a filesystem explorer using ``listdir()``, ``walk()``
   and the path utilities.
3. Write a program that analyses file sizes throughout a directory.
4. Build an environment-variable configuration manager.
5. Create a low-level file copying program using file descriptors.
6. Develop a system diagnostic tool that combines runtime,
   hardware and filesystem information.


Conclusion
----------

You have now explored the main features of the PyIOKitX
``System`` class.

You should understand how to:

* Inspect the Python runtime.
* Access environment variables.
* Work with directories and filesystem paths.
* Retrieve computer and operating system information.
* Inspect file sizes, permissions and modification times.
* Traverse directory structures.
* Retrieve disk usage and locate executables.
* Work with file descriptors.
* Access operating system constants.
* Perform basic time operations.

The ``System`` class provides a convenient interface to many
useful Python standard-library utilities, helping you build
applications that interact with their environment.



Next Steps
----------

Continue exploring the other PyIOKitX components:

* :doc:`Printer tutorial <printer>` - Learn how to create colourful
  and interactive terminal applications.
* :doc:`ASCII guide <ascii>` - ASCII implementations in PyIOKitX.
* :doc:`Color reference <color>` - Explore how colors work in PyIOKitX.
* :doc:`Logger guide <logger>` - A guide to logging with PyIOKitX.
* :doc:`Usage guide <usage>` - Explore the general usage of PyIOKitX.
* :doc:`Fun reference <fun>` - Explore the optional Fun dependency#
* :doc:`Utils reference <utils>` - Explore the general-purpose utilities in PyIOKitX
* :doc:`API reference <api>` - Explore the available classes and methods.
