
# Intelligent Threat Scoring Surveillance System (ITSSS)

## Abstract
This project presents a prototype implementation of an intelligent, camera-based surveillance system intended for sensitive environments such as banks, offices, and restricted areas. The system demonstrates how multiple visual indicators can be combined using a rule-based risk scoring mechanism to assess threat levels and reduce false alarms. The work emphasizes system design, explainability, and human-in-the-loop decision making rather than production-level deployment.


## 1. Introduction
Conventional surveillance systems primarily rely on basic motion detection techniques, which often result in frequent false alarms and lack contextual understanding of observed activities. There is a growing need for surveillance solutions that can assess the severity of a situation rather than generating binary alerts.

This project explores a risk-scoring based surveillance approach in which multiple visual cues are evaluated over time to determine the level of threat. The current implementation represents a functional prototype developed for academic purposes.


## 2. Problem Statement
Traditional camera-based monitoring systems suffer from the following limitations:
- High false alarm rates due to simple motion triggers
- Lack of prioritization between normal and suspicious activities
- Minimal support for operator decision-making

The objective of this project is to address these issues by introducing a threat scoring mechanism that evaluates risk progressively instead of relying on single-frame decisions.

---

## 3. Proposed Methodology
The proposed system processes a live camera feed and performs the following steps:
1. Captures video frames in real time
2. Detects motion-based activity
3. Extracts suspicious visual indicators using heuristic methods
4. Computes a cumulative threat score based on weighted parameters
5. Classifies the situation into LOW, MEDIUM, or HIGH alert levels
6. Notifies the operator and demonstrates remote alert capability

A human-in-the-loop design is maintained, ensuring that final authority and decision-making remain with a human operator.


## 4. Key Features (Prototype Scope)
- Real-time video capture and processing
- Motion-based activity detection
- Rule-based weighted threat scoring
- Multi-level alert classification
- Console-based alert logging
- Telegram-based remote alert notification (demonstration purpose)
- Modular and extensible software architecture


## 5. Prototype Nature and Limitations
This repository contains a proof-of-concept implementation developed with the following considerations:
- Focus on system logic and explainability
- Avoidance of black-box artificial intelligence models
- Simplified detection heuristics for academic demonstration

Advanced capabilities such as accurate weapon recognition, facial analysis using trained datasets, secure backend infrastructure, and large-scale deployment are outside the scope of this prototype and are identified as future work.


## 6. Future Scope
The system can be extended in future work to include:
- Deep learning-based object and behavior recognition
- Robust facial and mask analysis
- Secure databases for event storage and auditing
- Dedicated graphical operator dashboards
- Multi-camera and distributed system support
- Edge or cloud-based processing architectures
- Integration with authorized emergency response systems



## 7. Technologies Used
- Python
- OpenCV
- NumPy
- Modular software design principles
- Rule-based risk scoring logic


## 8. Project Structure

ITSSS/
├── main.py
├── requirements.txt
├── camera/
├── detection/
├── scoring/
├── alert/
├── ui/
└── logs/



## 9. Security and Ethical Considerations
- Sensitive credentials such as API tokens and chat identifiers are excluded from the repository.
- The system does not perform autonomous enforcement actions.
- The project is intended strictly for academic and research use.



## 10. Academic Context
This project was developed as part of an academic curriculum requirement. It demonstrates:
- Application of computer vision concepts
- Modular software development
- Iterative debugging and refinement
- Practical system design thinking


## 11. Conclusion
The Intelligent Threat Scoring Surveillance System represents a foundational prototype that highlights the feasibility of risk-based surveillance approaches. While the implementation is limited in scope, the underlying concept and architecture provide a strong basis for future research and real-world system development.
