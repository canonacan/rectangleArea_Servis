import rclpy
from rclpy.node import Node
from alan_interfaces.srv import RectangleArea


class RectangleAreaServer(Node):

    def __init__(self):
        super().__init__('rectangle_area_server')

        self.srv = self.create_service(
            RectangleArea,
            'rectangle_area',
            self.calculate_area
        )

        self.get_logger().info('Rectangle Area Server baslatildi.')

    def calculate_area(self, request, response):
        width = request.width
        height = request.height

        if width < 0 or height < 0:
            response.area = 0.0
            response.success = False

            self.get_logger().warning(
                'Negatif deger kabul edilmedi!'
            )
        else:
            response.area = width * height
            response.success = True

            self.get_logger().info(
                f'Gelen: width={width}, height={height}'
            )
            self.get_logger().info(
                f'Hesaplanan alan: {response.area}'
            )

        return response


def main(args=None):
    rclpy.init(args=args)
    node = RectangleAreaServer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
