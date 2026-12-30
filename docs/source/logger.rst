
Logger Tutorial
===============

Introduction
------------

The ``Logger`` module is an extended logging interface designed for Python
applications, particularly command-line applications.

Built on top of Python's standard ``logging`` module, PyIOKitX provides a
centralised interface for recording application events, monitoring execution,
identifying errors and maintaining persistent diagnostic information.

The module supports both console and file-based logging, with additional
features including rotating log files, custom logging levels, configurable
message formatting and logging filters.

Unlike a basic logging implementation, PyIOKitX allows developers to
construct detailed log formats by selecting exactly which information
should appear in each message.

The Logger module is designed to be flexible enough for small scripts
while also supporting more complex applications requiring structured
diagnostic information.

Features
--------

The Logger module provides:

* Standard Python logging functionality.
* Nine predefined logging levels.
* Custom logging level registration.
* Automatic console handler creation.
* Standard file logging.
* Size-based rotating file logging.
* Time-based rotating file logging.
* Highly configurable log formatting.
* Process and thread information.
* Source code location information.
* Custom event fields.
* Additional ``LogRecord`` attributes.
* Logging filters.
* Individual handler management.
* Automatic handler cleanup.
* Exception and traceback logging.
* Support for Python logging's message formatting arguments.

Installation
------------

Install PyIOKitX using pip:

.. code-block:: bash

   pip install pyiokitx

The Logger module uses Python's built-in ``logging`` module and the
``aenum`` package.

Getting Started
---------------

Import the required classes:

.. code-block:: python

   from pyiokit import Logger, LogStatus

Create a Logger instance:

.. code-block:: python

   logger = Logger("MyApplication")

By default, a console handler is automatically created and the minimum
logging level is set to ``WARNING``.

You can now record messages:

.. code-block:: python

   logger.info("Application started")
   logger.warning("Configuration file not found")
   logger.error("Unable to complete operation")

The logger will display messages that meet its configured logging threshold.

Creating a Logger
-----------------

The Logger class accepts three constructor arguments.

.. code-block:: python

   Logger(
       name=None,
       base_level=LogStatus.WARNING,
       console=True
   )

name
~~~~

The ``name`` argument identifies the logger.

.. code-block:: python

   logger = Logger("MyApplication")

Logger names are useful when multiple components of an application use
different logging instances.

If ``name`` is omitted, Python's root logger is used.

.. code-block:: python

   logger = Logger()

base_level
~~~~~~~~~~

The ``base_level`` argument specifies the minimum severity level processed
by the logger.

It accepts an integer or a ``LogStatus`` value.

.. code-block:: python

   logger = Logger(
       "MyApplication",
       base_level=LogStatus.DEBUG
   )

Messages below the configured threshold are ignored by the underlying
logger.

console
~~~~~~~

The ``console`` argument determines whether a console handler is
automatically created.

.. code-block:: python

   logger = Logger("MyApplication", console=False)

When disabled, no console handler is automatically added.

You can add one later using ``add_console()``.

Logging Levels
--------------

Logging levels classify messages according to their severity.

The Logger module provides the standard Python logging levels alongside
additional levels for more detailed control.

LogStatus
~~~~~~~~~

The ``LogStatus`` enum defines the available logging levels.

+----------+-------+-----------------------------------------------+
| Level    | Value | Description                                   |
+==========+=======+===============================================+
| NOTSET   | 0     | No specific logging threshold.                |
+----------+-------+-----------------------------------------------+
| TRACE    | 5     | Extremely detailed tracing information.       |
+----------+-------+-----------------------------------------------+
| DEBUG    | 10    | Detailed debugging information.               |
+----------+-------+-----------------------------------------------+
| VERBOSE  | 15    | Additional execution information.             |
+----------+-------+-----------------------------------------------+
| INFO     | 20    | General application information.              |
+----------+-------+-----------------------------------------------+
| NOTICE   | 25    | Noteworthy events that are not warnings.      |
+----------+-------+-----------------------------------------------+
| WARNING  | 30    | Events that may require attention.            |
+----------+-------+-----------------------------------------------+
| ERROR    | 40    | Errors that prevent an operation succeeding.  |
+----------+-------+-----------------------------------------------+
| CRITICAL | 50    | Serious application errors.                   |
+----------+-------+-----------------------------------------------+

TRACE
^^^^^

TRACE is the lowest predefined level after NOTSET.

It is intended for highly detailed diagnostic information that may be
useful when investigating complex application behaviour.

Typical uses include:

* Detailed execution paths.
* Internal processing information.
* Fine-grained diagnostic events.
* Detailed operation tracking.

DEBUG
^^^^^

DEBUG records information useful during development and troubleshooting.

It is useful for inspecting application state, understanding execution
and identifying unexpected behaviour.

VERBOSE
^^^^^^^

VERBOSE provides an additional level between DEBUG and INFO.

It is useful for recording execution details that are worth retaining
without treating them as ordinary informational events.

INFO
^^^^

INFO records general application activity.

Typical examples include:

* Application startup.
* Successful configuration loading.
* Completed operations.
* Successful file processing.
* Application shutdown.

NOTICE
^^^^^^

NOTICE records noteworthy events that do not necessarily indicate a problem.

It provides an additional distinction between ordinary informational
messages and events that deserve particular attention.

WARNING
^^^^^^^

WARNING indicates an unexpected situation that may require attention.

The application can generally continue operating.

ERROR
^^^^^

ERROR indicates that an operation has failed.

It is appropriate for failures that prevent a particular task from
completing successfully.

CRITICAL
^^^^^^^^

CRITICAL represents serious failures that may prevent an application
from continuing.

It should generally be reserved for particularly severe problems.

Changing the Logging Level
--------------------------

The ``set_level()`` method changes the minimum severity threshold.

.. code-block:: python

   logger.set_level(LogStatus.DEBUG)

The method also accepts string names and integer values.

.. code-block:: python

   logger.set_level("INFO")
   logger.set_level("WARNING")
   logger.set_level(10)

The string is converted into its corresponding numeric logging level.

An unrecognised string raises ``ValueError``.

Logging Messages
----------------

Logger provides dedicated methods for the most commonly used logging levels.

debug()
~~~~~~~

Records a DEBUG-level message.

.. code-block:: python

   logger.debug("Loading application configuration")

info()
~~~~~~

Records an INFO-level message.

.. code-block:: python

   logger.info("Application started successfully")

warning()
~~~~~~~~~

Records a WARNING-level message.

.. code-block:: python

   logger.warning("Optional configuration was not found")

error()
~~~~~~~

Records an ERROR-level message.

.. code-block:: python

   logger.error("Unable to process the requested file")

critical()
~~~~~~~~~~

Records a CRITICAL-level message.

.. code-block:: python

   logger.critical("Application encountered a critical failure")

trace()
~~~~~~~

Records a TRACE-level message.

.. code-block:: python

   logger.trace("Entering configuration processing")

verbose()
~~~~~~~~~

Records a VERBOSE-level message.

.. code-block:: python

   logger.verbose("Processing application configuration")

notice()
~~~~~~~~

Records a NOTICE-level message.

.. code-block:: python

   logger.notice("Configuration has been updated")

exception()
~~~~~~~~~~~

Records an ERROR-level message with exception information.

This method is particularly useful inside exception handlers.

.. code-block:: python

   try:
       result = 10 / 0
   except ZeroDivisionError:
       logger.exception("An arithmetic error occurred")

The active exception traceback is included in the logging record.

log()
~~~~~

The ``log()`` method allows a message to be recorded at an explicitly
specified severity level.

.. code-block:: python

   logger.log(LogStatus.NOTICE, "Important application event")

It accepts a level as a string, integer or ``LogStatus`` value.

.. code-block:: python

   logger.log("INFO", "Application is running")
   logger.log(30, "A warning occurred")
   logger.log(LogStatus.DEBUG, "Debugging information")

Message Formatting Arguments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The standard logging methods accept positional formatting arguments
and additional keyword arguments.

For example:

.. code-block:: python

   username = "Alex"
   logger.info("Welcome, %s", username)

This uses Python logging's built-in message formatting.

Additional keyword arguments can also be supplied.

.. code-block:: python

   logger.error(
       "Operation failed",
       exc_info=True
   )

The ``extra`` argument can provide additional attributes to a logging
record, which can be used by a custom formatter.

.. code-block:: python

   logger.info(
       "User operation completed",
       extra={"event_name": "user_operation"}
   )

Custom Logging Levels
---------------------

PyIOKitX allows developers to register additional logging levels at runtime.

This is useful when an application requires severity categories that are
not included in the predefined ``LogStatus`` enum.

The ``add_level()`` method registers a new level and creates a corresponding
convenience method on the Logger class.

.. code-block:: python

   logger.add_level("SUCCESS", 35)

After registration, the new method can be called:

.. code-block:: python

   logger.success("Operation completed successfully")

The custom level is also registered with Python's logging system.

Using the Generic Logging Method
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Custom levels can also be used with ``log()``.

.. code-block:: python

   logger.log("SUCCESS", "Everything completed")

Validation
~~~~~~~~~~

The ``add_level()`` method checks that:

* The level name is a valid Python identifier.
* The level name does not already exist in ``LogStatus``.
* The numeric level value is not already in use.

Invalid names or duplicate values raise ``ValueError``.

Custom level names are converted to uppercase during registration.

The convenience method is created using the lowercase version of the
registered name.

For example:

.. code-block:: python

   logger.add_level("SUCCESS", 35)

Creates:

.. code-block:: python

   logger.success("Task completed")

Custom levels are added to the ``LogStatus`` enum at runtime. This changes
the enum for the current Python process.

Note that convenience methods are added to the Logger class itself, so
they are available to other Logger instances in that process as well.

Logging Handlers
----------------

Handlers determine where logging messages are sent.

The Logger module supports several handler types through Python's
standard logging infrastructure.

Console Handler
~~~~~~~~~~~~~~~

The ``add_console()`` method adds a handler that writes messages to
the terminal.

.. code-block:: python

   logger.add_console()

An optional level can be supplied to restrict which messages the handler
accepts.

.. code-block:: python

   logger.add_console(level=LogStatus.ERROR)

This handler will only process ERROR and CRITICAL messages, subject to
the logger's own threshold.

Console handlers are useful for:

* Monitoring application execution.
* Displaying warnings and errors.
* Debugging command-line applications.
* Providing immediate diagnostic feedback.

File Handler
~~~~~~~~~~~~

The ``add_file()`` method writes logging messages to a file.

.. code-block:: python

   logger.add_file("application.log")

The method accepts the following arguments:

+----------+----------------+--------------------------------------+
| Argument | Default        | Description                          |
+==========+================+======================================+
| filename | Required       | Destination log file.                |
+----------+----------------+--------------------------------------+
| level    | None           | Optional handler logging threshold.  |
+----------+----------------+--------------------------------------+
| encoding | ``"utf-8"``    | File encoding.                       |
+----------+----------------+--------------------------------------+
| mode     | ``"a"``        | File opening mode.                   |
+----------+----------------+--------------------------------------+

Appending to a File
^^^^^^^^^^^^^^^^^^^

By default, the handler uses append mode.

.. code-block:: python

   logger.add_file("application.log", mode="a")

Existing log contents are retained.

Overwriting a File
^^^^^^^^^^^^^^^^^^

A file can be opened in write mode:

.. code-block:: python

   logger.add_file("application.log", mode="w")

This replaces the existing contents when the file is opened.

File Encoding
^^^^^^^^^^^^^

The default encoding is UTF-8.

.. code-block:: python

   logger.add_file(
       "application.log",
       encoding="utf-8"
   )

An optional minimum handler level can also be provided:

.. code-block:: python

   logger.add_file(
       "errors.log",
       level=LogStatus.ERROR
   )

Rotating File Handler
~~~~~~~~~~~~~~~~~~~~~

The ``add_rotating_file()`` method creates a size-based rotating file
handler.

This handler automatically rotates a log file when it reaches its
configured maximum size.

.. code-block:: python

   logger.add_rotating_file(
       "application.log",
       max_bytes=5_000_000,
       backup_count=5
   )

Arguments
^^^^^^^^^

+--------------+---------------+--------------------------------------+
| Argument     | Default       | Description                          |
+==============+===============+======================================+
| filename     | Required      | Destination log file.                |
+--------------+---------------+--------------------------------------+
| max_bytes    | 5,000,000     | Maximum current file size in bytes.  |
+--------------+---------------+--------------------------------------+
| backup_count | 5             | Number of backup files to retain.    |
+--------------+---------------+--------------------------------------+
| level        | None          | Optional handler logging threshold.  |
+--------------+---------------+--------------------------------------+
| encoding     | ``"utf-8"``   | File encoding.                       |
+--------------+---------------+--------------------------------------+

Maximum File Size
^^^^^^^^^^^^^^^^^

The ``max_bytes`` argument determines the maximum size of the active log
file before rotation occurs.

For example:

.. code-block:: python

   logger.add_rotating_file(
       "application.log",
       max_bytes=1_000_000
   )

This configures a maximum size of approximately 1 MB.

Backup Files
^^^^^^^^^^^^

The ``backup_count`` argument determines how many older log files are
retained.

For example:

.. code-block:: python

   logger.add_rotating_file(
       "application.log",
       max_bytes=1_000_000,
       backup_count=3
   )

Older backups are rotated as new ones are created.

A backup count of zero disables backup retention.

Timed Rotating File Handler
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``add_timed_file()`` method creates a time-based rotating file handler.

Instead of rotating according to file size, this handler rotates logs
according to a time interval.

.. code-block:: python

   logger.add_timed_file(
       "application.log",
       when="midnight",
       interval=1,
       backup_count=7
   )

Arguments
^^^^^^^^^

+--------------+----------------+--------------------------------------+
| Argument     | Default        | Description                          |
+==============+================+======================================+
| filename     | Required       | Destination log file.                |
+--------------+----------------+--------------------------------------+
| when         | ``"midnight"`` | Rotation interval unit.              |
+--------------+----------------+--------------------------------------+
| interval     | 1              | Number of time units between logs.   |
+--------------+----------------+--------------------------------------+
| backup_count | 7              | Number of backup files to retain.    |
+--------------+----------------+--------------------------------------+
| level        | None           | Optional handler logging threshold.  |
+--------------+----------------+--------------------------------------+
| encoding     | ``"utf-8"``    | File encoding.                       |
+--------------+----------------+--------------------------------------+

Rotation Intervals
^^^^^^^^^^^^^^^^^^

The ``when`` argument determines the time unit used for rotation.

Common options include:

+----------+----------------------------------+
| Value    | Meaning                          |
+==========+==================================+
| ``S``    | Seconds                          |
+----------+----------------------------------+
| ``M``    | Minutes                          |
+----------+----------------------------------+
| ``H``    | Hours                            |
+----------+----------------------------------+
| ``D``    | Days                             |
+----------+----------------------------------+
| ``midnight`` | Rotate at midnight           |
+----------+----------------------------------+

For example, to rotate every six hours:

.. code-block:: python

   logger.add_timed_file(
       "application.log",
       when="H",
       interval=6,
       backup_count=10
   )

To rotate every day:

.. code-block:: python

   logger.add_timed_file(
       "application.log",
       when="midnight",
       interval=1
   )

Choosing a Handler
~~~~~~~~~~~~~~~~~~

Different applications benefit from different logging strategies.

+-----------------------------+--------------------------------------+
| Handler                     | Purpose                              |
+=============================+======================================+
| Console                     | Immediate terminal output.           |
+-----------------------------+--------------------------------------+
| File                        | Persistent logging without rotation. |
+-----------------------------+--------------------------------------+
| Rotating file               | Limits active log file size.         |
+-----------------------------+--------------------------------------+
| Timed rotating file         | Organises logs by time period.       |
+-----------------------------+--------------------------------------+

Multiple handlers can be used simultaneously.

For example, an application can display all messages in the terminal
while saving only errors to a separate file.

.. code-block:: python

   logger = Logger("Application", base_level=LogStatus.DEBUG)

   logger.add_file(
       "errors.log",
       level=LogStatus.ERROR
   )

Handler Levels
~~~~~~~~~~~~~~

Handlers can have their own minimum logging levels.

A message must pass both the logger's threshold and the handler's
threshold before it is emitted by that handler.

For example:

.. code-block:: python

   logger = Logger(
       "Application",
       base_level=LogStatus.DEBUG
   )

   logger.add_file(
       "errors.log",
       level=LogStatus.ERROR
   )

The logger accepts DEBUG and higher messages, but the file handler
only accepts ERROR and CRITICAL messages.

Custom Formatting
-----------------

One of the most flexible features of the Logger module is its
``set_formatter()`` method.

It allows developers to construct logging formats by enabling or
disabling individual information fields.

Instead of relying on a fixed format, the formatter can be configured
to display timestamps, severity levels, process information, thread
information, source locations and custom attributes.

Basic Formatting
~~~~~~~~~~~~~~~~

The default formatter is:

.. code-block:: text

   %(asctime)s - %(levelname)s - %(message)s

An example output might look like:

.. code-block:: text

   09:30:15 - INFO - Application started

Configuring the Formatter
~~~~~~~~~~~~~~~~~~~~~~~~~

The ``set_formatter()`` method accepts several keyword-only options.

.. code-block:: python

   logger.set_formatter(
       separator=" | ",
       show_time=True,
       show_level=True,
       show_name=True,
       show_func=True
   )

The resulting format includes the enabled fields, separated by `|`.

Formatter Arguments
^^^^^^^^^^^^^^^^^^^
+----------------------+---------+------------------------------------------+
| Argument             | Default | Description                              |
+======================+=========+==========================================+
| separator            | " - "   | Separates enabled formatting fields.    |
+----------------------+---------+------------------------------------------+
| show_time            | True    | Includes the timestamp.                 |
+----------------------+---------+------------------------------------------+
| time_template        | %H:%M:%S| Timestamp formatting template.           |
+----------------------+---------+------------------------------------------+
| show_relative_time   | False   | Includes relative logging time.          |
+----------------------+---------+------------------------------------------+
| show_level           | True    | Includes the logging level name.         |
+----------------------+---------+------------------------------------------+
| show_level_num       | False   | Includes the numeric logging level.      |
+----------------------+---------+------------------------------------------+
| show_name            | False   | Includes the logger name.                |
+----------------------+---------+------------------------------------------+
| show_process         | False   | Includes the process ID.                |
+----------------------+---------+------------------------------------------+
| show_process_name    | False   | Includes the process name.              |
+----------------------+---------+------------------------------------------+
| show_thread          | False   | Includes the thread name.               |
+----------------------+---------+------------------------------------------+
| show_thread_id       | False   | Includes the thread ID.                 |
+----------------------+---------+------------------------------------------+
| show_task_name       | False   | Includes the asyncio task name.         |
+----------------------+---------+------------------------------------------+
| show_path            | False   | Includes the full source file path.     |
+----------------------+---------+------------------------------------------+
| show_location        | False   | Includes filename and line number.      |
+----------------------+---------+------------------------------------------+
| show_module          | False   | Includes the module name.               |
+----------------------+---------+------------------------------------------+
| show_func            | False   | Includes the function name.             |
+----------------------+---------+------------------------------------------+
| show_event           | False   | Includes the event_name field.          |
+----------------------+---------+------------------------------------------+
| **kwargs             | —       | Includes additional LogRecord fields.   |
+----------------------+---------+------------------------------------------+
Timestamp Formatting
^^^^^^^^^^^^^^^^^^^^

The ``show_time`` option controls whether a timestamp is included.

.. code-block:: python

   logger.set_formatter(
       show_time=True,
       time_template="%Y-%m-%d %H:%M:%S"
   )

The ``time_template`` argument uses Python's ``datetime`` formatting
directives.

Examples include:

* ``%H:%M:%S`` - Hours, minutes and seconds.
* ``%Y-%m-%d`` - Year, month and day.
* ``%d/%m/%Y`` - Day, month and year.
* ``%Y-%m-%d %H:%M:%S`` - Full date and time.

Relative Time
^^^^^^^^^^^^^

The ``show_relative_time`` option includes the number of milliseconds
since logging began.

.. code-block:: python

   logger.set_formatter(
       show_relative_time=True
   )

This is useful when investigating execution timing and understanding
the sequence of application events.

Logging Level Information
^^^^^^^^^^^^^^^^^^^^^^^^^

The ``show_level`` option controls whether the severity name appears.

.. code-block:: python

   logger.set_formatter(
       show_level=True,
       show_level_num=True
   )

The numeric level is displayed using the ``LVL:`` prefix.

Logger Name
^^^^^^^^^^^

The ``show_name`` option includes the logger's name.

.. code-block:: python

   logger.set_formatter(
       show_name=True
   )

This can be useful when multiple loggers are used in the same application.

Process Information
^^^^^^^^^^^^^^^^^^^

The formatter can include process information.

``show_process`` includes the process ID.

``show_process_name`` includes the process name.

.. code-block:: python

   logger.set_formatter(
       show_process=True,
       show_process_name=True
   )

This can be useful in applications that use multiprocessing.

Thread Information
^^^^^^^^^^^^^^^^^^

Thread information can also be included.

.. code-block:: python

   logger.set_formatter(
       show_thread=True,
       show_thread_id=True
   )

The options include the thread name and thread identifier.

Asyncio Task Information
^^^^^^^^^^^^^^^^^^^^^^^^

The ``show_task_name`` option includes the asyncio task name.

.. code-block:: python

   logger.set_formatter(
       show_task_name=True
   )

This requires the logging record to provide the corresponding
``taskName`` attribute.

Source Code Location
^^^^^^^^^^^^^^^^^^^^

The formatter supports two source-location options.

``show_path`` includes the complete source file path and line number.

.. code-block:: python

   logger.set_formatter(
       show_path=True
   )

``show_location`` includes the source filename and line number.

.. code-block:: python

   logger.set_formatter(
       show_location=True
   )

When both are enabled, ``show_path`` takes precedence.

Module and Function Information
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The ``show_module`` option includes the module name.

The ``show_func`` option includes the function name.

.. code-block:: python

   logger.set_formatter(
       show_module=True,
       show_func=True
   )

These options are particularly useful when debugging larger projects
containing multiple modules and functions.

Custom Event Fields
^^^^^^^^^^^^^^^^^^^

The ``show_event`` option includes a custom ``event_name`` attribute.

.. code-block:: python

   logger.set_formatter(
       show_event=True
   )

Messages must provide the required attribute:

.. code-block:: python

   logger.info(
       "User logged in",
       extra={"event_name": "LOGIN"}
   )

The resulting log format includes the event name.

Additional Custom Fields
^^^^^^^^^^^^^^^^^^^^^^^^

The formatter also accepts additional ``LogRecord`` attributes through
keyword arguments.

For example:

.. code-block:: python

   logger.set_formatter(
       show_name=True,
       username=True,
       request_id=True
   )

Messages must provide the corresponding attributes:

.. code-block:: python

   logger.info(
       "Request completed",
       extra={
           "username": "Alex",
           "request_id": "REQ-001"
       }
   )

Additional fields are formatted using their corresponding ``LogRecord``
attribute names.

Important Formatting Considerations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When enabling custom fields, the corresponding attributes must exist
on every record processed by the formatter.

If a required attribute is missing, Python's logging formatter can raise
a formatting error.

This also applies to ``event_name`` when ``show_event`` is enabled.

If multiple handlers use the Logger instance, the configured formatter
is applied to all handlers managed by that instance.

Changing the formatter updates the formatter on every registered handler.

Logging Filters
---------------

Filters allow developers to control which logging records are processed.

The ``add_filter()`` method attaches a Python logging filter to the
underlying logger.

.. code-block:: python

   import logging

   logger = Logger("Application")

   class IgnoreDebug(logging.Filter):
       def filter(self, record):
           return record.levelno > logging.DEBUG

   logger.add_filter(IgnoreDebug())

The filter determines whether a record should continue through the
logger's filtering process.

Filters are useful for:

* Excluding specific messages.
* Filtering by severity.
* Filtering by logger name.
* Applying application-specific logging rules.
* Controlling which records reach handlers.

PyIOKitX accepts standard ``logging.Filter`` objects, so custom filters
can use the full Python logging interface.

Handler Management
------------------

The Logger module provides methods for managing handlers after they
have been created.

Removing a Handler
~~~~~~~~~~~~~~~~~~

The ``remove_handler()`` method removes and closes a handler managed
by the Logger instance.

.. code-block:: python

   handler = logger.add_file("application.log")

   logger.remove_handler(handler)

The handler is removed from the underlying logger and closed.

Handlers that were not registered through the current Logger instance
are not removed by this method.

Clearing All Handlers
~~~~~~~~~~~~~~~~~~~~~

The ``clear_handlers()`` method removes and closes all handlers managed
by the current Logger instance.

.. code-block:: python

   logger.clear_handlers()

This is useful when reconfiguring an existing logger.

After clearing the handlers, new handlers can be added normally.

.. code-block:: python

   logger.clear_handlers()

   logger.add_console()
   logger.add_file("new_application.log")

Returned Handler Objects
~~~~~~~~~~~~~~~~~~~~~~~~

Handler creation methods return the underlying Python logging handler.

For example:

.. code-block:: python

   handler = logger.add_console()

   print(type(handler))

This allows developers to access additional configuration options
provided by Python's logging infrastructure.

Complete Examples
-----------------

Basic Application Logging
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from pyiokit import Logger, LogStatus

   logger = Logger(
       "MyApplication",
       base_level=LogStatus.DEBUG
   )

   logger.debug("Initialising application")
   logger.info("Application started")
   logger.notice("Configuration loaded")
   logger.warning("Optional feature unavailable")
   logger.error("Operation failed")
   logger.critical("Critical failure")

Multiple Logging Destinations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from pyiokit import Logger, LogStatus

   logger = Logger(
       "Application",
       base_level=LogStatus.DEBUG
   )

   logger.add_file(
       "application.log"
   )

   logger.add_file(
       "errors.log",
       level=LogStatus.ERROR
   )

   logger.info("Application started")
   logger.error("An error occurred")

The application logs to the console and the two configured files.
The error file only receives ERROR and CRITICAL messages.

Custom Formatting
~~~~~~~~~~~~~~~~~

.. code-block:: python

   from pyiokit import Logger, LogStatus

   logger = Logger(
       "MyApplication",
       base_level=LogStatus.DEBUG
   )

   logger.set_formatter(
       separator=" | ",
       show_time=True,
       show_level=True,
       show_name=True,
       show_module=True,
       show_func=True,
       show_location=True
   )

   logger.info("Application started")

Custom Logging Level
~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from pyiokit import Logger

   logger = Logger("Application")

   logger.add_level("SUCCESS", 35)

   logger.set_level("SUCCESS")

   logger.success("Application completed successfully")

Rotating Logs
~~~~~~~~~~~~~

.. code-block:: python

   from pyiokit import Logger, LogStatus

   logger = Logger(
       "Application",
       base_level=LogStatus.DEBUG,
       console=False
   )

   logger.add_rotating_file(
       "application.log",
       max_bytes=2_000_000,
       backup_count=5
   )

   logger.info("Application started")

   logger.add_timed_file(
       "daily.log",
       when="midnight",
       interval=1,
       backup_count=7
   )

   logger.warning("A warning occurred")

Exception Logging
~~~~~~~~~~~~~~~~~

.. code-block:: python

   from pyiokit import Logger

   logger = Logger("Application")

   try:
       with open("missing_file.txt", encoding="utf-8") as file:
           contents = file.read()

   except FileNotFoundError:
       logger.exception("Unable to open required file")

Cleaning Up
~~~~~~~~~~~

Handlers should be closed when they are no longer required.

.. code-block:: python

   from pyiokit import Logger

   logger = Logger("Application")

   logger.add_file("application.log")

   logger.info("Application finished")

   logger.clear_handlers()

This removes and closes every handler managed by the Logger instance.

Implementation Details
---------------------

The Logger class uses Python's standard logging infrastructure.

Each instance obtains its underlying logger through:

.. code-block:: python

   logging.getLogger(name)

The underlying logger is exposed through the ``logger`` attribute.

.. code-block:: python

   logger = Logger("Application")

   print(logger.logger)

This means that standard Python logging functionality remains accessible.

Handler Tracking
~~~~~~~~~~~~~~~~

PyIOKitX maintains a list of handlers created through the Logger instance.

This list is stored in the internal ``_handlers`` attribute.

It allows the class to:

* Apply formatter changes to registered handlers.
* Remove individual handlers.
* Close handlers when they are removed.
* Clear all managed handlers.

The list only tracks handlers registered through the current Logger instance.

Logger Propagation
~~~~~~~~~~~~~~~~~~

The Logger class sets ``propagate`` to ``False`` on the underlying
Python logger.

This prevents records from automatically propagating to ancestor loggers.

It helps avoid duplicate output when using the Logger class with
other logging configurations.

Shared Logger Names
~~~~~~~~~~~~~~~~~~~

Python's ``logging.getLogger()`` returns the same underlying logger
for the same name within a process.

Consequently, creating multiple PyIOKitX Logger instances with the
same name can result in them sharing the underlying logging object.

Each wrapper maintains its own handler list, so care should be taken
when configuring multiple instances with identical names.

Best Practices
--------------

Choose Appropriate Logging Levels
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use logging levels consistently.

Reserve DEBUG and TRACE for diagnostic information and use higher
severity levels for events requiring attention.

Avoid Excessive Logging
~~~~~~~~~~~~~~~~~~~~~~~

Too many log messages can make important information difficult to find.

Choose messages that provide useful information about application
behaviour.

Use Meaningful Logger Names
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Give loggers names that identify their purpose.

For example:

.. code-block:: python

   Logger("Database")
   Logger("Network")
   Logger("Application")

This can make logs easier to interpret in larger applications.

Use Rotating Files
~~~~~~~~~~~~~~~~~~

Long-running applications should consider using rotating file handlers.

This helps control storage usage and prevents individual log files
from growing indefinitely.

Avoid Sensitive Information
~~~~~~~~~~~~~~~~~~~~~~~~~~

Never include passwords, authentication tokens, private keys or other
sensitive information in log messages.

Log files may contain information that should not be publicly accessible.

Clean Up Handlers
~~~~~~~~~~~~~~~~~

Remove and close handlers when they are no longer required.

The ``clear_handlers()`` method provides a convenient way to clean up
all handlers managed by an instance.

Be Careful With Custom Formatters
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When enabling custom fields, make sure the corresponding attributes
are supplied with every relevant logging record.

Missing fields can cause formatting errors.

API Reference
-------------

Logger
~~~~~~

The main logging interface.

.. autoclass:: pyiokit.logger.Logger
   :members:
   :undoc-members:
   :show-inheritance:

LogStatus
~~~~~~~~~

The enumeration containing predefined logging levels.

.. autoclass:: pyiokit.logger.LogStatus
   :members:
   :undoc-members:
   :show-inheritance:

Related Documentation
---------------------

* :doc:`printer` - Terminal output and interactive command-line tools.
* :doc:`colors` - Colour conversion and terminal colour support.
* :doc:`system` - Operating system and runtime information.
* :doc:`ascii` - ASCII art and terminal decoration.

External Resources
------------------

* `Python Logging Documentation <https://docs.python.org/3/library/logging.html>`_
* `Python Logging HOWTO <https://docs.python.org/3/howto/logging.html>`_
* `Python Logging Handlers <https://docs.python.org/3/library/logging.handlers.html>`_
* `Python Logging Levels <https://docs.python.org/3/library/logging.html#logging-levels>`_
* `aenum Documentation <https://pypi.org/project/aenum/>`_
* `PyIOKitX on PyPI <https://pypi.org/project/pyiokitx/>`_


Next Steps
----------

Continue exploring the other PyIOKitX components:

* :doc:`Printer tutorial <printer>` - Learn how to create colourful
  and interactive terminal applications.
* :doc:`ASCII guide <ascii>` - ASCII implementations in PyIOKitX.
* :doc:`Color reference <color>` - Explore how colors work in PyIOKitX.
* :doc:`Usage guide <usage>` - Explore the general usage of PyIOKitX.
* :doc:`Fun reference <fun>` - Explore the optional Fun dependency
* :doc:`System reference <system>` - Explore the system class, a binding of os, sys, shutil, and platform.
* :doc:`Utils reference <utils>` - Explore the general-purpose utilities in PyIOKitX
* :doc:`API reference <api>` - Explore the available classes and methods.