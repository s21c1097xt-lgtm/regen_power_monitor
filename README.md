# regen_power_monitor

ROS 2のトピック通信を利用して、バッテリーの電圧と電流から回生電力を計算するパッケージです。

## 概要

このパッケージは、次の2つのトピックを購読します。

| トピック名 | メッセージ型 | 内容 |
|---|---|---|
| `/battery_voltage` | `std_msgs/msg/Float32` | バッテリー電圧 [V] |
| `/battery_current` | `std_msgs/msg/Float32` | バッテリー電流 [A] |

計算した回生電力を `/regen_power` トピックに発行します。

| トピック名 | メッセージ型 | 内容 |
|---|---|---|
| `/regen_power` | `std_msgs/msg/Float32` | 回生電力 [W] |

電流は、バッテリーに充電される向きを正、放電される向きを負として扱います。
回生電力は電圧と電流の積で計算し、放電中は 0 W とします。
電圧が負の値の場合は無効な値として扱います。

## 動作環境

- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Python 3.12

## インストール

ROS 2 Jazzyとcolconがインストールされている環境で、ワークスペースの `src` ディレクトリに配置してください。

```bash
$ cd ~/ros2_ws/src
$ git clone https://github.com/s21c1097xt-lgtm/regen_power_monitor.git
```

依存関係をインストールしてビルドします。

```bash
$ cd ~/ros2_ws
$ source /opt/ros/jazzy/setup.bash
$ rosdep install --from-paths src --ignore-src -r -y
$ colcon build --packages-select regen_power_monitor
$ source install/setup.bash
```

## 使用方法

### 1. ノードを起動する

```bash
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 run regen_power_monitor regen_power_monitor
```

### 2. 出力を確認する

別のターミナルで実行します。

```bash
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic echo /regen_power
```

### 3. 電圧と電流を送信する

さらに別のターミナルで実行します。

```bash
$ source /opt/ros/jazzy/setup.bash
$ ros2 topic pub --once /battery_voltage std_msgs/msg/Float32 "{data: 12.0}"
$ ros2 topic pub --once /battery_current std_msgs/msg/Float32 "{data: 2.0}"
```

この場合、回生電力として `24.0 W` が出力されます。
電流を `-2.0` にすると、放電中と判定されて `0.0 W` が出力されます。

## テスト

```bash
$ cd ~/ros2_ws
$ source /opt/ros/jazzy/setup.bash
$ colcon build --packages-select regen_power_monitor
$ colcon test --packages-select regen_power_monitor --event-handlers console_direct+
$ colcon test-result --verbose
```

## ライセンス

MIT License
詳細は `LICENSE` を参照してください。
