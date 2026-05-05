import rclpy
from rclpy.lifecycle import Node, State, TransitionCallbackReturn
from std_msgs.msg import String


class LifecyclePublisher(Node):

    def __init__(self):
        super().__init__('lifecycle_publisher')
        self.publisher_ = None
        self.timer_ = None

    def on_configure(self, state: State):
        self.get_logger().info("Configured")
        return TransitionCallbackReturn.SUCCESS

    def on_activate(self, state: State):
        self.get_logger().info("Activated")

        self.publisher_ = self.create_publisher(String, 'topic', 10)
        self.timer_ = self.create_timer(1.0, self.publish_callback)

        return TransitionCallbackReturn.SUCCESS

    def on_deactivate(self, state: State):
        self.get_logger().info("Deactivated")

        if self.timer_:
            self.timer_.cancel()
            self.timer_ = None

        if self.publisher_:
            self.destroy_publisher(self.publisher_)
            self.publisher_ = None

        return TransitionCallbackReturn.SUCCESS

    def publish_callback(self):
        if self.publisher_:
            msg = String()
            msg.data = "Hello Lifecycle"
            self.publisher_.publish(msg)
            self.get_logger().info(msg.data)


def main(args=None):
    rclpy.init(args=args)

    node = LifecyclePublisher()
    executor = rclpy.executors.SingleThreadedExecutor()
    executor.add_node(node)

    executor.spin()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
