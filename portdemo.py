#!/usr/bin/env python3

import psutil
import socket


def get_actual_source_port(target_ip, listen_port=None):
    """
    Get the actual source port used in network connections to the target IP.
    This captures the real port that ISPs would see in their logs.
    """
    port_info = {
        "listen_port": listen_port,
        "actual_source_port": None,
        "connection_type": None,
        "connection_status": None,
        "local_address": None,
        "remote_address": None,
    }

    try:
        # Get all network connections
        connections = psutil.net_connections(kind="inet")

        for conn in connections:
            # Check if this connection is to our target IP
            if (
                conn.raddr
                and conn.raddr.ip == target_ip
                and conn.status == psutil.CONN_ESTABLISHED
            ):

                port_info.update(
                    {
                        "actual_source_port": conn.laddr.port,  # This is the real source port
                        "connection_type": (
                            "TCP" if conn.type == socket.SOCK_STREAM else "UDP"
                        ),
                        "connection_status": conn.status,
                        "local_address": f"{conn.laddr.ip}:{conn.laddr.port}",
                        "remote_address": f"{conn.raddr.ip}:{conn.raddr.port}",
                    }
                )
                break

        # If no established connection found, look for any connection to this IP
        if port_info["actual_source_port"] is None:
            for conn in connections:
                if conn.raddr and conn.raddr.ip == target_ip:
                    port_info.update(
                        {
                            "actual_source_port": conn.laddr.port,
                            "connection_type": (
                                "TCP" if conn.type == socket.SOCK_STREAM else "UDP"
                            ),
                            "connection_status": conn.status,
                            "local_address": f"{conn.laddr.ip}:{conn.laddr.port}",
                            "remote_address": f"{conn.raddr.ip}:{conn.raddr.port}",
                        }
                    )
                    break

    except Exception as e:
        print(f"Error getting actual source port for {target_ip}: {str(e)}")

    return port_info


def main():
    print("=== Port Tracking Demonstration ===")
    print()

    # Get current connections
    connections = psutil.net_connections(kind="inet")
    active_ips = []

    print("Current active connections:")
    for conn in connections:
        if conn.raddr and conn.status == psutil.CONN_ESTABLISHED:
            local_addr = f"{conn.laddr.ip}:{conn.laddr.port}"
            remote_addr = f"{conn.raddr.ip}:{conn.raddr.port}"
            conn_type = "TCP" if conn.type == socket.SOCK_STREAM else "UDP"
            print(f"  {local_addr} -> {remote_addr} ({conn_type})")
            active_ips.append(conn.raddr.ip)

    print()
    print("=== Testing get_actual_source_port function ===")
    print()

    # Test with some active IPs
    test_ips = list(set(active_ips))[:3]  # Get first 3 unique IPs

    for ip in test_ips:
        print(f"Testing BitTorrent monitoring for IP: {ip}")

        # Simulate BitTorrent client configuration
        listen_port = 6881  # Typical BitTorrent port

        # Get actual port info
        port_info = get_actual_source_port(ip, listen_port)

        print(f"  BitTorrent listen port: {port_info['listen_port']}")
        print(f"  Actual source port: {port_info['actual_source_port']}")
        print(f"  Connection type: {port_info['connection_type']}")
        print(f"  Connection status: {port_info['connection_status']}")
        print(f"  Local address: {port_info['local_address']}")
        print(f"  Remote address: {port_info['remote_address']}")
        print()

        # Explain the difference
        if port_info["actual_source_port"]:
            print(f"  📋 For ISP disclosure request:")
            print(f"     - Use actual_source_port: {port_info['actual_source_port']}")
            print(f"     - NOT the BitTorrent listen port: {listen_port}")
            print(
                f"     - ISP logs show: {port_info['local_address']} -> {port_info['remote_address']}"
            )
        else:
            print(f"  ⚠️  No active connection found to {ip}")
        print("-" * 60)

    print()
    print("=== Summary ===")
    print("In BitTorrent monitoring context:")
    print("• port: BitTorrent client's configured listen port (e.g., 6881)")
    print(
        "• actual_source_port: OS-assigned port for outgoing connection (e.g., 42854)"
    )
    print("• remote_address: Full destination address (e.g., 140.82.112.21:443)")
    print()
    print(
        "🔑 Key Point: ISPs see actual_source_port in their logs, not the listen port!"
    )


if __name__ == "__main__":
    main()