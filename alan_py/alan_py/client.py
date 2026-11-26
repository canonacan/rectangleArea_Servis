
import sys

import rclpy
from rclpy.node import Node
from alan_interfaces.srv import RectangleArea


class RectangleAreaClient(Node):

    def __init__(self):
        super().__init__('rectangle_area_client')

        self.client = self.create_client(
            RectangleArea,
            'rectangle_area'
        )

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servis bekleniyor...')

    def send_request(self, width, height):
        request = RectangleArea.Request()
        request.width = width
        request.height = height

        return self.client.call_async(request)


def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 3:
        print('Kullanim: ros2 run alan_py client WIDTH HEIGHT')
        return

    try:
        width = float(sys.argv[1])
        height = float(sys.argv[2])
    except ValueError:
        print('Hata: Genislik ve yukseklik sayi olmalidir.')
        return

    node = RectangleAreaClient()
    future = node.send_request(width, height)

    rclpy.spin_until_future_complete(node, future)

    if future.result() is not None:
        response = future.result()

        if response.success:
            print(f'Dikdortgenin alani: {response.area}')
        else:
            print('Hata: Negatif deger kabul edilmedi!')
    else:
        print('Servisten yanit alinamadi.')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
