# opencv-face-filter
OpenCV Face Filter applies real-time augmented filters to detected faces using computer vision. It leverages Haar cascades or deep learning–based face detectors to track facial landmarks and overlay effects such as masks, sunglasses, or emojis. Supports webcam input, adjustable filters, and dynamic tracking

# 81 Face Landmark

| Region                         | Index Range | Count | Notes                                                                     |
| ------------------------------ | ----------- | ----- | ------------------------------------------------------------------------- |
| Jawline                        | 0–16        | 17    | Same as 68 model                                                          |
| Right eyebrow                  | 17–21       | 5     | —                                                                         |
| Left eyebrow                   | 22–26       | 5     | —                                                                         |
| Nose bridge                    | 27–30       | 4     | —                                                                         |
| Lower nose                     | 31–35       | 5     | —                                                                         |
| Right eye                      | 36–41       | 6     | —                                                                         |
| Left eye                       | 42–47       | 6     | —                                                                         |
| Outer lips                     | **48–59**   | 12    | Outer contour of mouth                                                    |
| Inner lips                     | **60–67**   | 8     | Inner contour (mouth opening)                                             |
| **Additional lips refinement** | **68–80**   | 13    | Extra detail points (better shape for lips, philtrum, chin midline, etc.) |
