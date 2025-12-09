#visualize
from feature_generation import StewartPlatformFeatureGenerator
generator = StewartPlatformFeatureGenerator()
features = generator.generate_features()
print("Generated Features:")
print(f"Pose Parameters: X={features['X']}, Y={features['Y']}, Z={features['Z']}")
print(f"Angle Parameters: A={features['A']}deg, B={features['B']}deg, C={features['C']}deg")
print(f"Platform Parameters: R1={features['R1']}, R2={features['R2']}")
print(f"Angle Distribution: D1={features['D1']}deg, E1={features['E1']}deg, D2={features['D2']}deg, E2={features['E2']}deg")
print(f"OBB Parameters: HB={features['HB']}, H1={features['H1']:.2f}, offset={features['offset']}")
print(f"Interference Detection: label={features['label']}")
print(f"OBB Min Distance: {features['obb_min_distance']:.2f}mm")
print(f"OBB Center Distance: {features['obb_center_distance']:.2f}mm")
print(f"OBB Angle: {features['obb_angle']:.2f}deg")
print(f"Actuator Lengths: {[f'{l:.2f}mm' for l in features['current_lengths']]}")
    
# 打印目标结果详细信息
target_result = features['target_result']
actuator_pair = target_result['actuator_pair']
obb_type_names = ['Cylinder-Cylinder', 'Cylinder-Motor', 'Motor-Cylinder', 'Motor-Motor']
target_obb_type = obb_type_names[target_result['min_idx']]
    
print(f"\nTarget Pair Details:")
print(f"Actuator Pair: {actuator_pair[0]+1}-{actuator_pair[1]+1}")
print(f"OBB Type: {target_obb_type}")
print(f"Distance: {target_result['min_distance']:.2f}mm")
print(f"Interference: {'Yes' if target_result['label'] == 1 else 'No'}")
    
# 创建可视化
viz_data = generator.create_visualization_data(features)
print("\nVisualization data generated and displayed with closest points and center connections") 