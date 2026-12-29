from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
from aenum import IntEnum, extend_enum
from pathlib import Path
from typing import Any


class LogStatus(IntEnum):
    """Define standard and custom logging levels.

    Provides the standard Python logging levels alongside additional
    levels such as TRACE, VERBOSE and NOTICE.

    Attributes:
        NOTSET: No logging level restriction.
        TRACE: Detailed tracing information (5).
        DEBUG: Debugging information (10).
        VERBOSE: More detailed output than INFO (15).
        INFO: General informational messages (20).
        NOTICE: Notable events that are not warnings (25).
        WARNING: Events that may require attention (30).
        ERROR: Errors that prevent an operation from succeeding (40).
        CRITICAL: Serious errors that may prevent an application
            from continuing (50).
    """

    NOTSET = 0
    TRACE = 5
    DEBUG = 10
    VERBOSE = 15
    INFO = 20
    NOTICE = 25
    WARNING = 30
    ERROR = 40
    CRITICAL = 50


for status in LogStatus:
    logging.addLevelName(status.value, status.name)


class Logger:
    """Configurable logging wrapper for CLI applications.

    Provides console and file logging, rotating log files, custom
    formatting, custom logging levels and standard logging methods.

    Attributes:
        name: Name associated with the logger.
        logger: Underlying Python logging.Logger instance.
        formatter: Current logging formatter.
    """

    def __init__(self, name: str | None = None, base_level: int | LogStatus = LogStatus.WARNING, console: bool = True) -> None:
        """Initialise a Logger instance.

        Args:
            name: Optional name identifying the logger. If omitted,
                Python's root logger is used.
            base_level: Minimum logging level processed by the logger.
            console: Whether to automatically add a console handler.
        """
        self.name = name
        self.logger = logging.getLogger(name)
        self.logger.setLevel(base_level)
        self.logger.propagate = False
        self._handlers: list[logging.Handler] = []
        self.formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s", datefmt="%H:%M:%S")

        if console:
            self.add_console()

    @staticmethod
    def _get_level(level: str | int | LogStatus) -> int:
        """Convert a logging level into its numeric representation.

        Args:
            level: Logging level supplied as a name, integer or LogStatus.

        Returns:
            Numeric logging level.

        Raises:
            ValueError: If a supplied string is not a recognised level.
        """
        if isinstance(level, str):
            value = logging.getLevelName(level.upper())
            if not isinstance(value, int):
                raise ValueError(f"Invalid logging level: {level}")
            return value

        return int(level)

    def set_level(self, level: str | int | LogStatus) -> None:
        """Change the minimum logging level.

        Messages below this level will be ignored by the logger.

        Args:
            level: New logging level as a name, integer or LogStatus.
        """
        self.logger.setLevel(self._get_level(level))

    def set_formatter(self, *, separator: str = " - ", show_time: bool = True, time_template: str | None = "%H:%M:%S", show_relative_time: bool = False, show_level: bool = True, show_level_num: bool = False, show_name: bool = False, show_process: bool = False, show_process_name: bool = False, show_thread: bool = False, show_thread_id: bool = False, show_task_name: bool = False, show_path: bool = False, show_location: bool = False, show_module: bool = False, show_func: bool = False, show_event: bool = False, **kwargs: bool) -> None:
        """Configure the format of logging messages.

        Individual fields can be enabled to customise the information
        included in each log message. Additional LogRecord attributes
        can be included through keyword arguments.

        Args:
            separator: String placed between enabled format fields.
            show_time: Include the formatted timestamp.
            time_template: Format used for timestamps, such as '%H:%M:%S'.
            show_relative_time: Include milliseconds since logging began.
            show_level: Include the logging level name.
            show_level_num: Include the numeric logging level.
            show_name: Include the logger name.
            show_process: Include the process ID.
            show_process_name: Include the process name.
            show_thread: Include the thread name.
            show_thread_id: Include the thread ID.
            show_task_name: Include the asyncio task name.
            show_path: Include the full source file path and line number.
            show_location: Include the source filename and line number.
            show_module: Include the module name.
            show_func: Include the function name.
            show_event: Include the custom event_name field.
            **kwargs: Additional LogRecord attributes to include when
                their corresponding values are True.

        Note:
            When show_event is enabled, log records must provide an
            event_name attribute. Additional custom fields must also
            exist on every record formatted with this formatter.
        """
        fields = {
            "time": "%(asctime)s",
            "relative_time": "+%(relativeCreated)dms",
            "level": "%(levelname)s",
            "level_num": "LVL:%(levelno)d",
            "name": "%(name)s",
            "process": "PID:%(process)d",
            "process_name": "%(processName)s",
            "thread": "%(threadName)s",
            "thread_id": "TID:%(thread)d",
            "task_name": "Task:%(taskName)s",
            "module": "%(module)s",
            "func": "%(funcName)s()",
            "event": "[%(event_name)s]",
        }

        options = {
            "time": show_time,
            "relative_time": show_relative_time,
            "level": show_level,
            "level_num": show_level_num,
            "name": show_name,
            "process": show_process,
            "process_name": show_process_name,
            "thread": show_thread,
            "thread_id": show_thread_id,
            "task_name": show_task_name,
            "module": show_module,
            "func": show_func,
            "event": show_event,
        }

        if show_path:
            fields["path"] = "%(pathname)s:%(lineno)d"
            options["path"] = True
        elif show_location:
            fields["location"] = "%(filename)s:%(lineno)d"
            options["location"] = True

        parts = [fields[field] for field, enabled in options.items() if enabled]

        for field, enabled in kwargs.items():
            if enabled:
                parts.append(f"{field}=%({field})s")

        parts.append("%(message)s")

        self.formatter = logging.Formatter(fmt=separator.join(parts), datefmt=time_template)

        for handler in self._handlers:
            handler.setFormatter(self.formatter)

    def _add_handler(self, handler: logging.Handler) -> logging.Handler:
        """Configure and register a logging handler.

        Args:
            handler: Handler to attach to the underlying logger.

        Returns:
            The registered handler.
        """
        handler.setFormatter(self.formatter)
        self.logger.addHandler(handler)
        self._handlers.append(handler)
        return handler

    def add_console(self, level: str | int | LogStatus | None = None) -> logging.Handler:
        """Add a handler that outputs log messages to the terminal.

        Args:
            level: Optional minimum level for this handler.
                If omitted, the handler inherits the logger's effective level.

        Returns:
            The created console handler.
        """
        handler = logging.StreamHandler()

        if level is not None:
            handler.setLevel(self._get_level(level))

        return self._add_handler(handler)

    def add_file(self, filename: str | Path, level: str | int | LogStatus | None = None, encoding: str = "utf-8", mode: str = "a") -> logging.Handler:
        """Add a handler that writes log messages to a file.

        Args:
            filename: Destination log file.
            level: Optional minimum logging level for this handler.
            encoding: File encoding.
            mode: File opening mode, normally 'a' or 'w'.

        Returns:
            The created file handler.
        """
        handler = logging.FileHandler(filename, mode=mode, encoding=encoding)

        if level is not None:
            handler.setLevel(self._get_level(level))

        return self._add_handler(handler)

    def add_rotating_file(self, filename: str | Path, max_bytes: int = 5_000_000, backup_count: int = 5, level: str | int | LogStatus | None = None, encoding: str = "utf-8") -> logging.Handler:
        """Add a size-based rotating file handler.

        When the current log file reaches its configured size, it is
        rotated and an older backup may be removed.

        Args:
            filename: Destination log file.
            max_bytes: Maximum size of the current log file in bytes.
            backup_count: Number of backup files to retain.
            level: Optional minimum logging level for this handler.
            encoding: File encoding.

        Returns:
            The created rotating file handler.
        """
        handler = RotatingFileHandler(filename, maxBytes=max_bytes, backupCount=backup_count, encoding=encoding)

        if level is not None:
            handler.setLevel(self._get_level(level))

        return self._add_handler(handler)

    def add_timed_file(self, filename: str | Path, when: str = "midnight", interval: int = 1, backup_count: int = 7, level: str | int | LogStatus | None = None, encoding: str = "utf-8") -> logging.Handler:
        """Add a time-based rotating file handler.

        Log files are rotated at intervals determined by the supplied
        schedule.

        Args:
            filename: Destination log file.
            when: Rotation interval, such as 'S', 'M', 'H', 'D'
                or 'midnight'.
            interval: Number of specified time units between rotations.
            backup_count: Number of backup files to retain.
            level: Optional minimum logging level for this handler.
            encoding: File encoding.

        Returns:
            The created timed rotating file handler.
        """
        handler = TimedRotatingFileHandler(filename, when=when, interval=interval, backupCount=backup_count, encoding=encoding)

        if level is not None:
            handler.setLevel(self._get_level(level))

        return self._add_handler(handler)

    def add_filter(self, filter_: logging.Filter) -> None:
        """Attach a filter to the underlying logger.

        Filters can be used to decide which log records are processed.

        Args:
            filter_: Logging filter to attach.
        """
        self.logger.addFilter(filter_)

    def remove_handler(self, handler: logging.Handler) -> None:
        """Remove and close a handler managed by this Logger.

        Args:
            handler: Handler to remove.
        """
        if handler in self._handlers:
            self.logger.removeHandler(handler)
            handler.close()
            self._handlers.remove(handler)

    def clear_handlers(self) -> None:
        """Remove and close all handlers managed by this Logger."""
        for handler in self._handlers[:]:
            self.remove_handler(handler)

    def debug(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log a debugging message.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options, such as extra or exc_info.
        """
        self.logger.debug(msg, *args, **kwargs)

    def info(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log an informational message.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.info(msg, *args, **kwargs)

    def warning(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log a warning message.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.warning(msg, *args, **kwargs)

    def error(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log an error message.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.error(msg, *args, **kwargs)

    def critical(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log a critical error message.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.critical(msg, *args, **kwargs)

    def exception(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log an error message with exception information.

        Normally called from within an exception handler to include
        the active exception traceback.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.exception(msg, *args, **kwargs)

    def log(self, level: str | int | LogStatus, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log a message at a specified logging level.

        Args:
            level: Logging level as a name, integer or LogStatus.
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.log(self._get_level(level), msg, *args, **kwargs)

    def trace(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log a trace-level message.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.log(LogStatus.TRACE, msg, *args, **kwargs)

    def verbose(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log a verbose message.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.log(LogStatus.VERBOSE, msg, *args, **kwargs)

    def notice(self, msg: str, *args: Any, **kwargs: Any) -> None:
        """Log a notice-level message.

        Args:
            msg: Message or formatting string.
            *args: Arguments used for message formatting.
            **kwargs: Additional logging options.
        """
        self.logger.log(LogStatus.NOTICE, msg, *args, **kwargs)

    def add_level(self, name: str, value: int) -> None:
        """Register a custom logging level and create a matching method.

        The new level is added to LogStatus and registered with Python's
        logging system. A convenience method named after the level is
        added to the Logger class.

        Args:
            name: Name of the custom level, such as 'SUCCESS'.
            value: Numeric value assigned to the level.

        Raises:
            ValueError: If the name is not a valid identifier, the name
                already exists, or the numeric value is already in use.
        """
        name = name.upper()

        if not name.isidentifier():
            raise ValueError("Level name must be a valid identifier")

        if name in LogStatus.__members__:
            raise ValueError(f"Level {name} already exists")

        if any(status.value == value for status in LogStatus):
            raise ValueError(f"Level value {value} is already in use")

        extend_enum(LogStatus, name, value)
        logging.addLevelName(value, name)

        def log_method(msg: str, *args: Any, **kwargs: Any) -> None:
            self.logger.log(value, msg, *args, **kwargs)

        setattr(Logger, name.lower(), log_method)