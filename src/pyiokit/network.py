from __future__ import annotations

import socket
import webbrowser
import urllib.parse
import subprocess
import platform
import time
from pathlib import Path
from typing import Any


class Network:
    """A collection of networking, URL, HTTP and DNS utilities.

    Provides methods for hostname resolution, connection checks, browser
    operations, HTTP requests, network statistics and DNS lookups.

    Optional dependencies:
        requests: HTTP requests and file downloads.
        psutil: Network interface and traffic information.
        dnspython: DNS record lookups.
    """

    # SEARCH AND BROWSER

    @staticmethod
    def search_web(query: str, engine: str = "google") -> bool:
        """Open a web search in the selected search engine.

        Args:
            query: Search terms.
            engine: Search engine identifier.

        Returns:
            True if the browser opened successfully, otherwise False.

        Raises:
            ValueError: If the search engine is unsupported.
        """
        engines = {
            "google": "https://www.google.com/search?q={}",
            "bing": "https://www.bing.com/search?q={}",
            "duckduckgo": "https://duckduckgo.com/?q={}",
            "yahoo": "https://search.yahoo.com/search?p={}",
            "ecosia": "https://www.ecosia.org/search?q={}",
            "brave": "https://search.brave.com/search?q={}",
            "startpage": "https://www.startpage.com/sp/search?query={}",
            "qwant": "https://www.qwant.com/?q={}",
            "mojeek": "https://www.mojeek.com/search?q={}",
            "yandex": "https://yandex.com/search/?text={}",
            "baidu": "https://www.baidu.com/s?wd={}",
            "ask": "https://www.ask.com/web?q={}",
        }

        engine = engine.lower()

        if engine not in engines:
            raise ValueError(f"Unsupported search engine: {engine}")

        url = engines[engine].format(urllib.parse.quote_plus(query))
        return webbrowser.open(url)

    @staticmethod
    def open_url(url: str) -> bool:
        """Open a URL using the default web browser.

        Args:
            url: URL to open.

        Returns:
            True if the browser opened successfully.
        """
        return webbrowser.open(url)

    @staticmethod
    def open_new_tab(url: str) -> bool:
        """Open a URL in a new browser tab.

        Args:
            url: URL to open.

        Returns:
            True if the browser opened successfully.
        """
        return webbrowser.open_new_tab(url)

    @staticmethod
    def open_new_window(url: str) -> bool:
        """Open a URL in a new browser window.

        Args:
            url: URL to open.

        Returns:
            True if the browser opened successfully.
        """
        return webbrowser.open_new(url)

    # HOSTNAME AND SOCKET INFORMATION

    @staticmethod
    def get_hostname() -> str:
        """Return the local computer's hostname."""
        return socket.gethostname()

    @staticmethod
    def get_fqdn() -> str:
        """Return the local computer's fully qualified domain name."""
        return socket.getfqdn()

    @staticmethod
    def get_local_ip() -> str | None:
        """Determine the local IPv4 address used for network routing.

        Returns:
            The selected local IPv4 address, or None if unavailable.
        """
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
                sock.connect(("192.0.2.1", 80))
                return sock.getsockname()[0]
        except OSError:
            return None

    @staticmethod
    def get_local_ipv6() -> str | None:
        """Determine the local IPv6 address used for network routing.

        Returns:
            The selected local IPv6 address, or None if unavailable.
        """
        try:
            with socket.socket(socket.AF_INET6, socket.SOCK_DGRAM) as sock:
                sock.connect(("2001:4860:4860::8888", 80))
                return sock.getsockname()[0]
        except OSError:
            return None

    @staticmethod
    def get_host_ip(host: str) -> str:
        """Resolve a hostname to an IPv4 address.

        Args:
            host: Hostname to resolve.

        Returns:
            The resolved IPv4 address.

        Raises:
            socket.gaierror: If the hostname cannot be resolved.
        """
        return socket.gethostbyname(host)

    @staticmethod
    def get_addresses(host: str) -> list[str]:
        """Retrieve unique IPv4 and IPv6 addresses for a hostname.

        Args:
            host: Hostname to resolve.

        Returns:
            A list of unique IP addresses.
        """
        results = socket.getaddrinfo(host, None)
        return list(dict.fromkeys(result[4][0] for result in results))

    @staticmethod
    def get_host_info(host: str) -> tuple[str, list[str], list[str]]:
        """Retrieve canonical hostname, aliases and IPv4 addresses.

        Args:
            host: Hostname to resolve.

        Returns:
            A tuple containing the canonical hostname, aliases and addresses.
        """
        return socket.gethostbyname_ex(host)

    @staticmethod
    def get_peer_name(sock: socket.socket) -> tuple:
        """Return the remote address associated with a connected socket.

        Args:
            sock: Connected socket.

        Returns:
            Remote socket address information.
        """
        return sock.getpeername()

    @staticmethod
    def get_socket_name(sock: socket.socket) -> tuple:
        """Return the local address associated with a socket.

        Args:
            sock: Socket to inspect.

        Returns:
            Local socket address information.
        """
        return sock.getsockname()

    @staticmethod
    def get_socket_family(sock: socket.socket) -> socket.AddressFamily:
        """Return the address family used by a socket.

        Args:
            sock: Socket to inspect.

        Returns:
            Its address family, such as AF_INET or AF_INET6.
        """
        return sock.family

    @staticmethod
    def get_socket_type(sock: socket.socket) -> socket.SocketKind:
        """Return the communication type of a socket.

        Args:
            sock: Socket to inspect.

        Returns:
            Its socket type, such as SOCK_STREAM or SOCK_DGRAM.
        """
        return sock.type

    @staticmethod
    def get_protocol_name(protocol: int) -> str:
        """Resolve a protocol number to its registered name.

        Args:
            protocol: Numeric protocol identifier.

        Returns:
            Protocol name.
        """
        return socket.getprotobynumber(protocol)

    @staticmethod
    def get_service_port(service: str, protocol: str = "tcp") -> int:
        """Retrieve the standard port assigned to a service.

        Args:
            service: Service name, such as 'http'.
            protocol: Transport protocol, normally 'tcp' or 'udp'.

        Returns:
            Service port number.
        """
        return socket.getservbyname(service, protocol)

    @staticmethod
    def get_service_name(port: int, protocol: str = "tcp") -> str:
        """Resolve a service name from its port number.

        Args:
            port: Port number.
            protocol: Transport protocol, normally 'tcp' or 'udp'.

        Returns:
            Registered service name.
        """
        return socket.getservbyport(port, protocol)

    # CONNECTION CHECKS

    @staticmethod
    def is_connected(timeout: float = 3.0) -> bool:
        """Check whether an external TCP connection can be established.

        Args:
            timeout: Maximum connection time in seconds.

        Returns:
            True if a connection succeeds, otherwise False.
        """
        try:
            with socket.create_connection(("1.1.1.1", 443), timeout=timeout):
                return True
        except OSError:
            return False

    @staticmethod
    def check_port(host: str, port: int, timeout: float = 3.0) -> bool:
        """Check whether a TCP connection to a destination succeeds.

        Args:
            host: Destination hostname or IP address.
            port: Destination TCP port.
            timeout: Maximum connection time in seconds.

        Returns:
            True if the connection succeeds, otherwise False.
        """
        try:
            with socket.create_connection((host, port), timeout=timeout):
                return True
        except OSError:
            return False

    @staticmethod
    def get_connection_status(host: str, port: int, timeout: float = 3.0) -> bool:
        """Return whether a TCP connection to a destination succeeds.

        Args:
            host: Destination hostname or IP address.
            port: Destination TCP port.
            timeout: Maximum connection time in seconds.

        Returns:
            True if the connection succeeds, otherwise False.
        """
        return Network.check_port(host, port, timeout)

    @staticmethod
    def get_connection_latency(host: str, port: int, timeout: float = 3.0) -> float | None:
        """Measure the time required to establish a TCP connection.

        Args:
            host: Destination hostname or IP address.
            port: Destination TCP port.
            timeout: Maximum connection time in seconds.

        Returns:
            Connection time in milliseconds, or None if unsuccessful.
        """
        start = time.perf_counter()

        try:
            with socket.create_connection((host, port), timeout=timeout):
                return (time.perf_counter() - start) * 1000
        except OSError:
            return None

    @staticmethod
    def ping(host: str, timeout: float = 3.0) -> bool:
        """Check whether a host responds to a system ping request.

        Args:
            host: Hostname or IP address to test.
            timeout: Maximum time to wait for the command.

        Returns:
            True if the ping command succeeds, otherwise False.
        """
        command = ["ping"]

        if platform.system() == "Windows":
            command += ["-n", "1"]
        else:
            command += ["-c", "1"]

        command.append(host)

        try:
            result = subprocess.run(
                command,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=timeout,
                check=False
            )
            return result.returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            return False

    # URL UTILITIES

    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Check the basic structure of an HTTP or HTTPS URL.

        This checks URL structure only; it does not test reachability.

        Args:
            url: URL to validate.

        Returns:
            True if the URL has a supported scheme and hostname.
        """
        try:
            parsed = urllib.parse.urlparse(url)
            return (
                parsed.scheme in ("http", "https")
                and bool(parsed.hostname)
                and parsed.port is not None or (
                    parsed.scheme in ("http", "https")
                    and bool(parsed.hostname)
                    and parsed.port is None
                )
            )
        except ValueError:
            return False

    @staticmethod
    def get_url_domain(url: str) -> str | None:
        """Extract the hostname from a URL.

        Args:
            url: URL to inspect.

        Returns:
            Hostname, or None if unavailable.
        """
        return urllib.parse.urlparse(url).hostname

    @staticmethod
    def get_url_scheme(url: str) -> str:
        """Extract the scheme from a URL.

        Args:
            url: URL to inspect.

        Returns:
            URL scheme, such as 'https'.
        """
        return urllib.parse.urlparse(url).scheme

    @staticmethod
    def get_url_path(url: str) -> str:
        """Extract the path component from a URL.

        Args:
            url: URL to inspect.

        Returns:
            URL path.
        """
        return urllib.parse.urlparse(url).path

    @staticmethod
    def get_url_port(url: str) -> int | None:
        """Extract the explicit port number from a URL.

        Args:
            url: URL to inspect.

        Returns:
            Port number, or None if not specified.

        Raises:
            ValueError: If the port is malformed or out of range.
        """
        return urllib.parse.urlparse(url).port

    @staticmethod
    def get_url_query(url: str) -> dict[str, list[str]]:
        """Parse query parameters from a URL.

        Args:
            url: URL to inspect.

        Returns:
            Dictionary mapping parameter names to their values.
        """
        return urllib.parse.parse_qs(urllib.parse.urlparse(url).query)

    @staticmethod
    def get_url_fragment(url: str) -> str:
        """Extract the fragment identifier from a URL.

        Args:
            url: URL to inspect.

        Returns:
            Fragment without the leading '#'.
        """
        return urllib.parse.urlparse(url).fragment

    @staticmethod
    def join_url(base: str, path: str) -> str:
        """Combine a base URL with a relative path.

        Args:
            base: Base URL.
            path: Relative path or URL.

        Returns:
            Combined URL.
        """
        return urllib.parse.urljoin(base, path)

    # HTTP REQUESTS

    @staticmethod
    def _request(method: str, url: str, **kwargs: Any) -> Any:
        """Send an HTTP request using the optional requests package.

        Args:
            method: HTTP method.
            url: Destination URL.
            **kwargs: Additional arguments passed to requests.request().
                A timeout of 30 seconds is used unless supplied.

        Returns:
            A requests Response object.

        Raises:
            ImportError: If requests is not installed.
            requests.RequestException: If the request fails.
        """
        try:
            import requests
        except ImportError as exc:
            raise ImportError(
                "Install the network dependencies with "
                "pip install 'pyiokitx[network]'"
            ) from exc

        kwargs.setdefault("timeout", 30)
        return requests.request(method, url, **kwargs)

    @staticmethod
    def get(url: str, **kwargs: Any) -> Any:
        """Send an HTTP GET request.

        Args:
            url: Destination URL.
            **kwargs: Additional requests arguments.

        Returns:
            HTTP response object.
        """
        return Network._request("GET", url, **kwargs)

    @staticmethod
    def post(url: str, data: Any = None, **kwargs: Any) -> Any:
        """Send an HTTP POST request.

        Args:
            url: Destination URL.
            data: Optional request body.
            **kwargs: Additional requests arguments.

        Returns:
            HTTP response object.
        """
        return Network._request("POST", url, data=data, **kwargs)

    @staticmethod
    def put(url: str, data: Any = None, **kwargs: Any) -> Any:
        """Send an HTTP PUT request.

        Args:
            url: Destination URL.
            data: Optional request body.
            **kwargs: Additional requests arguments.

        Returns:
            HTTP response object.
        """
        return Network._request("PUT", url, data=data, **kwargs)

    @staticmethod
    def patch(url: str, data: Any = None, **kwargs: Any) -> Any:
        """Send an HTTP PATCH request.

        Args:
            url: Destination URL.
            data: Optional request body.
            **kwargs: Additional requests arguments.

        Returns:
            HTTP response object.
        """
        return Network._request("PATCH", url, data=data, **kwargs)

    @staticmethod
    def delete(url: str, **kwargs: Any) -> Any:
        """Send an HTTP DELETE request.

        Args:
            url: Destination URL.
            **kwargs: Additional requests arguments.

        Returns:
            HTTP response object.
        """
        return Network._request("DELETE", url, **kwargs)

    @staticmethod
    def head(url: str, **kwargs: Any) -> Any:
        """Send an HTTP HEAD request.

        Args:
            url: Destination URL.
            **kwargs: Additional requests arguments.

        Returns:
            HTTP response object.
        """
        return Network._request("HEAD", url, **kwargs)

    @staticmethod
    def options(url: str, **kwargs: Any) -> Any:
        """Send an HTTP OPTIONS request.

        Args:
            url: Destination URL.
            **kwargs: Additional requests arguments.

        Returns:
            HTTP response object.
        """
        return Network._request("OPTIONS", url, **kwargs)

    @staticmethod
    def get_status_code(url: str, **kwargs: Any) -> int:
        """Retrieve the HTTP status code from a GET request.

        Args:
            url: Destination URL.
            **kwargs: Additional requests arguments.

        Returns:
            HTTP status code.
        """
        return Network.get(url, **kwargs).status_code

    @staticmethod
    def get_headers(url: str, **kwargs: Any) -> Any:
        """Retrieve HTTP response headers using a HEAD request.

        Args:
            url: Destination URL.
            **kwargs: Additional requests arguments.

        Returns:
            Response headers.
        """
        return Network.head(url, **kwargs).headers

    @staticmethod
    def download_file(url: str, path: str | Path, timeout: float = 30.0) -> Path:
        """Download a file to a local destination.

        The response is downloaded in chunks to avoid loading the entire
        file into memory.

        Args:
            url: URL of the file.
            path: Local destination path.
            timeout: Maximum request time in seconds.

        Returns:
            Path to the downloaded file.

        Raises:
            ImportError: If requests is not installed.
            requests.RequestException: If the download fails.
            OSError: If the destination cannot be written.
        """
        try:
            import requests
        except ImportError as exc:
            raise ImportError(
                "Install the network dependencies with "
                "pip install 'pyiokitx[network]'"
            ) from exc

        destination = Path(path)
        destination.parent.mkdir(parents=True, exist_ok=True)

        with requests.get(url, stream=True, timeout=timeout) as response:
            response.raise_for_status()

            with destination.open("wb") as file:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        file.write(chunk)

        return destination

    @staticmethod
    def get_response_time(url: str, **kwargs: Any) -> float:
        """Measure the duration of an HTTP GET request.

        Args:
            url: Destination URL.
            **kwargs: Additional requests arguments.

        Returns:
            Request duration in milliseconds.
        """
        start = time.perf_counter()
        response = Network.get(url, **kwargs)

        try:
            return (time.perf_counter() - start) * 1000
        finally:
            response.close()

    # NETWORK INTERFACES AND STATISTICS

    @staticmethod
    def get_interfaces() -> list[str]:
        """Retrieve available network interface names.

        Requires the optional psutil package.

        Returns:
            List of interface names.
        """
        try:
            import psutil
        except ImportError as exc:
            raise ImportError(
                "Install the network dependencies with "
                "pip install 'pyiokitx[network]'"
            ) from exc

        return list(psutil.net_if_addrs())

    @staticmethod
    def get_interface_addresses() -> dict:
        """Retrieve addresses assigned to network interfaces.

        Requires the optional psutil package.

        Returns:
            Dictionary mapping interface names to address information.
        """
        try:
            import psutil
        except ImportError as exc:
            raise ImportError(
                "Install the network dependencies with "
                "pip install 'pyiokitx[network]'"
            ) from exc

        return psutil.net_if_addrs()

    @staticmethod
    def get_interface_stats() -> dict:
        """Retrieve statistics for network interfaces.

        Requires the optional psutil package.

        Returns:
            Dictionary mapping interface names to interface statistics.
        """
        try:
            import psutil
        except ImportError as exc:
            raise ImportError(
                "Install the network dependencies with "
                "pip install 'pyiokitx[network]'"
            ) from exc

        return psutil.net_if_stats()

    @staticmethod
    def get_interface_status() -> dict[str, bool]:
        """Retrieve the operational status of network interfaces.

        Requires the optional psutil package.

        Returns:
            Dictionary mapping interface names to their up/down status.
        """
        return {
            name: stats.isup
            for name, stats in Network.get_interface_stats().items()
        }

    @staticmethod
    def get_io_counters() -> Any:
        """Retrieve system-wide network input/output counters.

        Requires the optional psutil package.

        Returns:
            Network I/O counter information.
        """
        try:
            import psutil
        except ImportError as exc:
            raise ImportError(
                "Install the network dependencies with "
                "pip install 'pyiokitx[network]'"
            ) from exc

        return psutil.net_io_counters()

    @staticmethod
    def get_bytes_sent() -> int:
        """Return the total number of bytes sent over the network."""
        return Network.get_io_counters().bytes_sent

    @staticmethod
    def get_bytes_received() -> int:
        """Return the total number of bytes received over the network."""
        return Network.get_io_counters().bytes_recv

    @staticmethod
    def get_packets_sent() -> int:
        """Return the total number of network packets sent."""
        return Network.get_io_counters().packets_sent

    @staticmethod
    def get_packets_received() -> int:
        """Return the total number of network packets received."""
        return Network.get_io_counters().packets_recv

    @staticmethod
    def get_connections() -> list:
        """Retrieve available network connection information.

        Requires the optional psutil package.

        Returns:
            List of internet connection information.

        Note:
            Some operating systems restrict access to connection details.
        """
        try:
            import psutil
        except ImportError as exc:
            raise ImportError(
                "Install the network dependencies with "
                "pip install 'pyiokitx[network]'"
            ) from exc

        return psutil.net_connections(kind="inet")

    # DNS RECORDS

    @staticmethod
    def dns_lookup(host: str, record_type: str = "A", timeout: float = 3.0) -> list[str]:
        """Retrieve DNS records for a hostname.

        Uses the optional dnspython package.

        Args:
            host: Domain name to query.
            record_type: DNS record type, such as A, AAAA, MX or TXT.
            timeout: Maximum time in seconds to wait for the query.

        Returns:
            List of matching DNS record values.

        Raises:
            ImportError: If dnspython is not installed.
            ValueError: If the record type is unsupported.
            dns.exception.DNSException: If the DNS query fails.
        """
        try:
            import dns.resolver
        except ImportError as exc:
            raise ImportError(
                "Install the network dependencies with "
                "pip install 'pyiokitx[network]'"
            ) from exc

        supported = {"A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA"}

        record_type = record_type.upper()

        if record_type not in supported:
            raise ValueError(
                f"Unsupported DNS record type: {record_type}. "
                f"Choose from: {', '.join(sorted(supported))}"
            )

        resolver = dns.resolver.Resolver()
        resolver.timeout = timeout
        resolver.lifetime = timeout

        answers = resolver.resolve(host, record_type)

        return [record.to_text() for record in answers]

    @staticmethod
    def get_a_records(host: str) -> list[str]:
        """Retrieve DNS A records containing IPv4 addresses.

        Args:
            host: Domain name to query.

        Returns:
            List of IPv4 addresses.
        """
        return Network.dns_lookup(host, "A")

    @staticmethod
    def get_aaaa_records(host: str) -> list[str]:
        """Retrieve DNS AAAA records containing IPv6 addresses.

        Args:
            host: Domain name to query.

        Returns:
            List of IPv6 addresses.
        """
        return Network.dns_lookup(host, "AAAA")

    @staticmethod
    def get_mx_records(host: str) -> list[str]:
        """Retrieve DNS mail exchange records.

        Args:
            host: Domain name to query.

        Returns:
            List of mail exchange records.
        """
        return Network.dns_lookup(host, "MX")

    @staticmethod
    def get_ns_records(host: str) -> list[str]:
        """Retrieve DNS name server records.

        Args:
            host: Domain name to query.

        Returns:
            List of name server records.
        """
        return Network.dns_lookup(host, "NS")

    @staticmethod
    def get_txt_records(host: str) -> list[str]:
        """Retrieve DNS text records.

        Args:
            host: Domain name to query.

        Returns:
            List of text records.
        """
        return Network.dns_lookup(host, "TXT")

    @staticmethod
    def get_cname_records(host: str) -> list[str]:
        """Retrieve DNS canonical name records.

        Args:
            host: Domain name to query.

        Returns:
            List of canonical name records.
        """
        return Network.dns_lookup(host, "CNAME")

    @staticmethod
    def get_soa_records(host: str) -> list[str]:
        """Retrieve DNS start-of-authority records.

        Args:
            host: Domain name to query.

        Returns:
            List containing SOA record information.
        """
        return Network.dns_lookup(host, "SOA")