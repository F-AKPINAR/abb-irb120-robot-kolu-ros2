import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/faruk/abb_irb120_ros2/install/abb_irb120_moveit'
