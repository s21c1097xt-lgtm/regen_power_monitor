# Copyright (c) 2026 Kentaro Harata
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL
# THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.

import math

import rclpy
from rclpy.node import Node
from regen_power_monitor.power_calculation import calculate_regen_power
from std_msgs.msg import Float32


class RegenPowerMonitor(Node):
    """Monitor regenerative power from battery voltage and current."""

    def __init__(self):
        super().__init__('regen_power_monitor')

        self.voltage = None
        self.current = None

        self.publisher = self.create_publisher(
            Float32,
            '/regen_power',
            10
        )

        self.voltage_subscription = self.create_subscription(
            Float32,
            '/battery_voltage',
            self.voltage_callback,
            10
        )

        self.current_subscription = self.create_subscription(
            Float32,
            '/battery_current',
            self.current_callback,
            10
        )

        self.get_logger().info('Regen power monitor started')

    def voltage_callback(self, message):
        """Receive battery voltage."""
        if not math.isfinite(message.data) or message.data < 0:
            self.get_logger().warning('Invalid battery voltage received')
            return

        self.voltage = message.data
        self.publish_power()

    def current_callback(self, message):
        """Receive battery current."""
        if not math.isfinite(message.data):
            self.get_logger().warning('Invalid battery current received')
            return

        self.current = message.data
        self.publish_power()

    def publish_power(self):
        """Publish regenerative power when both readings are available."""
        if self.voltage is None or self.current is None:
            return

        power = calculate_regen_power(self.voltage, self.current)

        message = Float32()
        message.data = float(power)
        self.publisher.publish(message)

        self.get_logger().info(
            f'Regenerative power: {power:.2f} W'
        )


def main(args=None):
    """Run the ROS 2 node."""
    rclpy.init(args=args)
    node = RegenPowerMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
