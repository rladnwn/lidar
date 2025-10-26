#!/usr/bin/env python
# -*- coding: utf-8 -*-

# ROS 1 Python 라이브러리 임포트
import rospy
# 라이다 데이터 메시지 타입 (3D 포인트 클라우드) 임포트
from sensor_msgs.msg import PointCloud2
# PointCloud2 데이터를 쉽게 처리하기 위한 유틸리티 임포트
import sensor_msgs.point_cloud2 as pc2 

def lidar_callback(data):
    """
    라이다 포인트 클라우드 데이터가 수신될 때마다 호출되는 콜백 함수
    """
    
    # 1. 포인트 수 확인 (데이터 필드 이용)
    # PointCloud2의 width * height 는 전체 포인트 수를 나타냅니다.
    num_points = data.width * data.height 
    
    # 2. 간단한 정보 출력
    rospy.loginfo("--- 라이다 데이터 수신 완료 ---")
    rospy.loginfo("프레임 ID: %s", data.header.frame_id)
    rospy.loginfo("총 포인트 수: %d", num_points)
    
    # 3. 데이터 처리 예시: 처음 5개 포인트의 (x, y, z) 좌표 출력
    points_to_show = 5
    rospy.loginfo("처음 %d개 포인트 좌표:", points_to_show)
    
    # pc2.read_points()를 사용하여 PointCloud2 데이터에서 (x, y, z) 좌표를 추출합니다.
    point_generator = pc2.read_points(data, field_names=('x', 'y', 'z'), skip_nans=True)
    
    for i, point in enumerate(point_generator):
        if i >= points_to_show:
            break
        # point는 (x, y, z) 튜플입니다.
        rospy.loginfo("  [x:%.2f, y:%.2f, z:%.2f]", point[0], point[1], point[2])

def lidar_subscriber():
    """
    ROS 노드를 초기화하고 구독을 설정하는 메인 함수
    """
    # 1. 노드 초기화
    rospy.init_node('lidar_subscriber', anonymous=True)

    # 2. 구독자(Subscriber) 설정
    # LIMO의 3D 라이다는 보통 '/velodyne_points' 또는 '/ouster/points' 등의 토픽을 사용합니다.
    # ⭐사용 중인 라이다 토픽 이름으로 반드시 변경하세요.⭐
    rospy.Subscriber(
        "/velodyne_points",  # 구독할 기본 라이다 토픽 이름
        PointCloud2,         # 메시지 타입
        lidar_callback       # 데이터 수신 시 호출될 함수
    )

    rospy.loginfo("LIMo 라이다 센서 데이터 구독을 시작합니다. 토픽: /velodyne_points")
    
    # 3. ROS 이벤트 루프 시작
    rospy.spin()

if __name__ == '__main__':
    try:
        lidar_subscriber()
    except rospy.ROSInterruptException:
        pass


if __name__ == '__main__':
    try:
        lidar_subscriber()
    except rospy.ROSInterruptException:
        pass

