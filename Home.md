
# Kubi Modular Desk Pet System 

Kubi is a modular desk pet platform designed to create an interactive and expressive desktop companion using embedded systems, sensors, wireless communication, and animated visual feedback.

Built around the DevLab ecosystem and the Pulsar ESP32 series, Kubi combines motion sensing, OLED-based emotions, modular expansion, and wireless connectivity into a customizable development platform suitable for makers, students, educators, and embedded developers.

Kubi can display emotions, react to movement, enter idle animation modes, visualize system status, and serve as a platform for experimentation with sensors, IoT, and embedded AI applications.

<div align="center">
    <a href="#"><img src="https://img.shields.io/badge/version-1.0-blue.svg" alt="Version"></a>
    <a href="#"><img src="https://img.shields.io/badge/language-Python-lightgrey.svg" alt="Language"></a>
    <a href="#"><img src="https://img.shields.io/badge/language-C-lightgrey.svg" alt="Language"></a>
    <a href="#"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License"></a>
    <br>
</div>

<div align="center">
  <img src="./assets/General/kubi.png" width="450px" alt="Kubi Desk Pet">
</div>

## Project Resources

- Main code repository: [UNIT-Electronics-MX/unit_kubi_pulsar_desk_pet](https://github.com/UNIT-Electronics-MX/unit_kubi_pulsar_desk_pet)
- Mechanics files: [hardware/mechanics](https://github.com/UNIT-Electronics-MX/unit_kubi_pulsar_desk_pet/tree/main/hardware/mechanics)
- Product reference manual (PDF, Spanish): [unit_product_reference_v_1_1_0_kubi.pdf](https://unit-electronics-mx.github.io/unit_kubi_pulsar_desk_pet/hardware/product-reference/unit_product_reference_v_1_1_0_kubi.pdf)

## Features

- Animated emotional expressions on OLED display
- Motion and orientation detection using BMI270
- Modular QWIIC/DevLab ecosystem connectivity
- Wireless communication support via ESP32-C6/H2
- Battery-powered portable operation
- Expandable sensor architecture
- Interactive idle and reaction states
- Designed for experimentation and education
- Compatible with Arduino, MicroPython, and native SDK development

# System Architecture

Kubi is based on a modular architecture that allows multiple peripherals and sensors to be connected through standardized QWIIC interfaces.

Main subsystems include:

<div align="center">

| Module | Function | Sugested Link(s) | 
|:---:|:---:|:---:|
| Pulsar ESP32-C6/H2 | Main processing and connectivity | [UNIT Electronics](https://uelectronics.com/producto/unit-pulsar-esp32-c6/) / [UNIT Electronics](https://uelectronics.com/producto/pulsar-esp32-h2-ble5-thread-zigbee-unit-devlab/) |
| OLED SSD1306 | Facial expressions and status visualization | [UNIT Electronics](https://uelectronics.com/producto/display-oled-azul-y-blanco-128x64-0-96-i2c-ssd1306/) |
| BMI270 IMU | Motion and orientation sensing | [UNIT Electronics](https://uelectronics.com/producto/bmi270-sensor-inercial-imu-6dof-i2c-spi-unit-devlab/) |
| LiPo Battery System | Portable power supply | [UNIT Electronics](https://uelectronics.com/producto/bateria-lipo-3-7v-400mah-602035/) |
| QWIIC Expansion Hub | Modular sensor connectivity | [UNIT/DevLab Wiki](https://wiki.uelectronics.com/) |
| DevLab Ecosystem Modules | Future expansion support | [UNIT/DevLab Wiki](https://wiki.uelectronics.com/) |

</div>

<div align="center">
  <img src="assets/rotation_animation.gif" width="300px" alt="Kubi 3D Rotation">
  <p><i>3D rotating view of the Kubi Desk Pet</i></p>
</div>

## License

All hardware and documentation in this project are licensed under the **MIT License**.  
Please refer to [`LICENSE.md`](LICENSE.md) for full terms.

<div align="center">
  <sub>Template created by UNIT Electronics • Adapt this file to document your board!</sub>
</div>
