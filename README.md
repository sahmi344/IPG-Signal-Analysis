# IPG System Development: Hardware Testing, Firmware and Signal Analysis

Project documentation for the Impedance Plethysmography (IPG) work carried out at HTIC, IIT Madras. It covers hardware testing of the Howland Current Pump and multiplexer circuits, ESP32 firmware for electrode switching, signal analysis for the grid electrode conference paper, evaluation of the AD630 modulator/demodulator, and bipolar versus tetrapolar comparison using the MAX30009 Evaluation Kit.

## Contents

- [Chapter 3: IPG Custom Board Hardware Testing](#chapter-3-ipg-custom-board-hardware-testing)
  - [3.1 Introduction](#31-introduction)
  - [3.2 Howland Current Pump Testing](#32-howland-current-pump-testing)
  - [3.3 ADG1408 Multiplexer Testing](#33-adg1408-multiplexer-testing)
  - [3.4 MUX and HCP Integrated Testing](#34-mux-and-hcp-integrated-testing)
  - [3.5 Practical Issues Identified During Hardware Testing](#35-practical-issues-identified-during-hardware-testing)
  - [3.6 Application of Engineering Knowledge](#36-application-of-engineering-knowledge)
  - [3.7 Quality Assurance Practices](#37-quality-assurance-practices)
  - [3.8 Health, Safety and Professional Practices](#38-health-safety-and-professional-practices)
  - [3.9 Experience Gained](#39-experience-gained)
- [Chapter 4: Firmware for MUX Control](#chapter-4-firmware-for-mux-control)
  - [4.1 Introduction](#41-introduction)
  - [4.2 IPG Electrode Configuration](#42-ipg-electrode-configuration)
  - [4.3 Firmware Development for MUX Control](#43-firmware-development-for-mux-control)
  - [4.4 Verification of MUX Switching Logic Using LEDs](#44-verification-of-mux-switching-logic-using-leds)
  - [4.5 Practical Issues Identified During Firmware Development](#45-practical-issues-identified-during-firmware-development)
  - [4.6 Application of Engineering Knowledge](#46-application-of-engineering-knowledge)
  - [4.7 Quality Assurance Practices](#47-quality-assurance-practices)
  - [4.8 Health, Safety and Professional Practices](#48-health-safety-and-professional-practices)
  - [4.9 Experience Gained](#49-experience-gained)
- [Chapter 5: Results and Analysis for Grid Electrode Conference Paper](#chapter-5-results-and-analysis-for-grid-electrode-conference-paper)
  - [5.1 Introduction](#51-introduction)
  - [5.2 Conversion of Acquired Data](#52-conversion-of-acquired-data)
  - [5.3 IPG Signal Processing](#53-ipg-signal-processing)
  - [5.4 Signal Quality Analysis](#54-signal-quality-analysis)
  - [5.5 Analysis of Grid Electrode Configurations](#55-analysis-of-grid-electrode-configurations)
  - [5.6 Results for Radial Measurement](#56-results-for-radial-measurement)
  - [5.7 Practical Issues Identified During Signal Analysis](#57-practical-issues-identified-during-signal-analysis)
  - [5.8 Application of Engineering Knowledge](#58-application-of-engineering-knowledge)
  - [5.9 Quality Assurance Practices](#59-quality-assurance-practices)
  - [5.10 Professional Practices](#510-professional-practices)
  - [5.11 Experience Gained](#511-experience-gained)
- [Chapter 6: Evaluation of AD630 as Modulator and Demodulator for AFE](#chapter-6-evaluation-of-ad630-as-modulator-and-demodulator-for-afe)
  - [6.1 Introduction](#61-introduction)
  - [6.2 AD630 as a Modulator](#62-ad630-as-a-modulator)
  - [6.3 AD630 Testing with Radial Artery Signal](#63-ad630-testing-with-radial-artery-signal)
  - [6.4 AD630 Testing with Different Carrier Signals](#64-ad630-testing-with-different-carrier-signals)
  - [6.5 Comparison of AD630 Test Conditions](#65-comparison-of-ad630-test-conditions)
  - [6.6 Practical Issues Identified During Testing](#66-practical-issues-identified-during-testing)
  - [6.7 Application of Engineering Knowledge](#67-application-of-engineering-knowledge)
  - [6.8 Quality Assurance Practices](#68-quality-assurance-practices)
  - [6.9 Health, Safety and Professional Practices](#69-health-safety-and-professional-practices)
  - [6.10 Experience Gained](#610-experience-gained)
- [Chapter 7: Bipolar and Tetrapolar Comparison Using MAX30009 Evaluation Kit](#chapter-7-bipolar-and-tetrapolar-comparison-using-max30009-evaluation-kit)
  - [7.2 Python-Based Data Analysis](#72-python-based-data-analysis)
  - [7.3 Radial Artery Measurements](#73-radial-artery-measurements)
  - [7.4 Carotid Artery Measurements](#74-carotid-artery-measurements)
  - [7.5 Brachial Artery Measurements](#75-brachial-artery-measurements)
  - [7.6 Comparison of Bipolar and Tetrapolar Measurements](#76-comparison-of-bipolar-and-tetrapolar-measurements)
  - [7.7 Practical Issues Identified During Analysis](#77-practical-issues-identified-during-analysis)
  - [7.8 Application of Engineering Knowledge](#78-application-of-engineering-knowledge)
  - [7.9 Quality Assurance Practices](#79-quality-assurance-practices)
  - [7.10 Health, Safety and Professional Practices](#710-health-safety-and-professional-practices)
  - [7.11 Experience Gained](#711-experience-gained)

---

## Chapter 3: IPG Custom Board Hardware Testing

### 3.1 Introduction

Hardware testing was carried out as an important stage in the development of the Impedance Plethysmography (IPG) system to verify the functionality of the developed circuits before system integration. The testing activities mainly focused on the Howland Current Pump (HCP_V02R01) and the ADG1408-based current and voltage multiplexer circuits. The Howland Current Pump was tested using different load resistances to examine its ability to maintain a constant current output under varying load conditions. The multiplexer circuits were tested using the NI Virtual Bench by applying test signals and observing the corresponding outputs for different selection states. These tests were performed to verify the current injection and voltage acquisition paths required for the 4 × 4 multi-grid electrode system. This chapter describes the hardware testing procedures, practical issues identified during testing, engineering knowledge applied, and the quality assurance practices followed during the validation process.

### 3.2 Howland Current Pump Testing

The Howland Current Pump (HCP_V02R01) was tested to verify its ability to provide a constant current output when different load resistances were connected to its output. This testing was important because the HCP was intended to provide controlled current injection into the IPG measurement system. The output voltage across the load resistance was measured while the load condition was varied. The measured voltage values were used to assess the behavior of the current source under different loading conditions.

#### 3.2.1 Testing with 1 kΩ Load Resistance

The first HCP testing configuration was carried out using a 1 kΩ resistor as the load. The voltage developed across the load resistor was measured while the HCP was operated under the selected test conditions. The corresponding test setup and measured voltage response are presented in Figure 3.1.

<p align="center">
  <img src="images/figure-3-1-howland-current-pump-testing-different-load-conditions.png" alt="Figure 3.1: Howland Current Pump Testing with Different Load Conditions Using a 1 kΩ Load Resistor" width="537">
  <br>
  <em>Figure 3.1: Howland Current Pump Testing with Different Load Conditions Using a 1 kΩ Load Resistor</em>
</p>

As shown in **Figure 3.1**, the voltage across the 1 kΩ load resistor was observed during the HCP testing. The measured voltage provided an indication of the current delivered by the current pump under the applied load condition.

#### 3.2.2 Testing with 100 Ω Load Resistance

The HCP was further tested using a **100 Ω resistor** as the load. The purpose of using a different resistance value was to observe the behavior of the current pump under a substantially different load condition. The voltage developed across the 100 Ω resistor was measured and compared with the measurements obtained using the other load conditions. The corresponding test is shown in **Figure 3.2**.

<p align="center">
  <img src="images/figure-3-2-howland-current-pump-testing-different-load-conditions.png" alt="Figure 3.2: Howland Current Pump Testing with Different Load Conditions Using a 100 Ω Load Resistor" width="537">
  <br>
  <em>Figure 3.2: Howland Current Pump Testing with Different Load Conditions Using a 100 Ω Load Resistor</em>
</p>

As shown in **Figure 3.2**, the voltage across the 100 Ω load resistor was observed during the testing process. Testing with different resistance values allowed the output behaviour of the HCP to be examined under varying load conditions. The results were used to verify whether the current output remained sufficiently consistent for the intended IPG application.

### 3.3 ADG1408 Multiplexer Testing

The ADG1408 8-to-1 analogue multiplexer was tested to verify the switching operation of the current and voltage multiplexer circuits used in the IPG system. The multiplexer allows one of several input or output paths to be selected according to the applied control signals. The testing was carried out using the NI Virtual Bench, which was used to apply the required test signals and observe the multiplexer output. Different combinations of the selection control pins were tested to verify the corresponding channel selection.

#### 3.3.1 MUX Output Testing for S1 Selection

The first multiplexer test was carried out by applying the control-pin configuration **000**. Under this configuration, the corresponding multiplexer channel **S1** was selected. The input test signal and the resulting output were observed using the NI Virtual Bench. The test arrangement and observed output are presented in **Figure 3.3**.

<p align="center">
  <img src="images/figure-3-3-adg1408-8to1-multiplexer-testing-s1-selection-controlpin.png" alt="Figure 3.3: ADG1408 8-to-1 Multiplexer Testing for S1 Selection with Control-Pin Configuration 000" width="547">
  <br>
  <em>Figure 3.3: ADG1408 8-to-1 Multiplexer Testing for S1 Selection with Control-Pin Configuration 000</em>
</p>

As shown in **Figure 3.3**, the S1 channel was selected when the control inputs were configured as 000. The observed output was used to verify that the selected channel was correctly connected to the multiplexer output.

#### 3.3.2 MUX Output Testing for S5 Selection

The multiplexer was subsequently tested using the control-pin configuration **100** to select the **S5** channel. The corresponding output was observed using the NI Virtual Bench to verify the switching operation of the multiplexer. The test result is presented in **Figure 3.4**.

<p align="center">
  <img src="images/figure-3-4-adg1408-8to1-multiplexer-testing-s5-selection-controlpin.png" alt="Figure 3.4: ADG1408 8-to-1 Multiplexer Testing for S5 Selection with Control-Pin Configuration 100" width="536">
  <br>
  <em>Figure 3.4: ADG1408 8-to-1 Multiplexer Testing for S5 Selection with Control-Pin Configuration 100</em>
</p>

As shown in Figure 3.4, the S5 channel was selected when the control inputs were configured as 100. The observed output was used to confirm the correct response of the multiplexer to the applied digital selection signals.

### 3.4 MUX and HCP Integrated Testing

After verifying the individual operation of the multiplexer, further testing was carried out by combining the multiplexer with the Howland Current Pump. This testing was performed to verify the switching of the current injection and measurement paths through different electrode selections. The tests were particularly relevant to the development of the **4 × 4 multi-grid electrode system**, where different electrode combinations are required for current injection and voltage measurement.

#### 3.4.1 Testing with HCP MUX 1 S1 and MUX 2 S3

In the first combined test, HCP MUX 1 was configured to S1 and MUX 2 was configured to S3. The corresponding probe points were connected across the selected resistor to observe the output generated through the selected current and voltage paths. The observed output is presented in Figure 3.5.

<p align="center">
  <img src="images/figure-3-5-mux-output-hcp-mux-1-selected-at.png" alt="Figure 3.5: MUX Output with HCP MUX 1 Selected at S1 and MUX 2 Selected at S3" width="535">
  <br>
  <em>Figure 3.5: MUX Output with HCP MUX 1 Selected at S1 and MUX 2 Selected at S3</em>
</p>

As shown in **Figure 3.5**, the selected MUX channels provided the required signal path through the circuit. The measurement across the selected resistor was used to verify the combined operation of the HCP and multiplexer sections.

#### 3.4.2 Change of MUX Selection from S1 to S3

A further test was performed by changing the selection of HCP MUX 1 from S1 to S3, while maintaining the corresponding selection of the second multiplexer. The purpose of this test was to observe whether the output measurement changed according to the selected switching path. The resulting output is shown in Figure 3.6.

<p align="center">
  <img src="images/figure-3-6-mux-output-hcp-mux-1-selection-changed.png" alt="Figure 3.6: MUX Output with HCP MUX 1 Selection Changed from S1 to S3" width="535">
  <br>
  <em>Figure 3.6: MUX Output with HCP MUX 1 Selection Changed from S1 to S3</em>
</p>

As shown in **Figure 3.6**, changing the MUX selection resulted in a corresponding change in the measurement path. This test provided verification that different electrode paths could be selected through the multiplexer control signals.

### 3.5 Practical Issues Identified During Hardware Testing

Several practical considerations were identified during the hardware testing process. The output voltage of the Howland Current Pump was dependent on the connected load resistance, and therefore different load conditions had to be tested to evaluate the behaviour of the current source. In the multiplexer testing, the correct selection of channels depended on the applied control-pin combinations. Therefore, each selection state had to be tested individually to verify the corresponding output path. When the HCP and multiplexer circuits were tested together, additional attention was required to ensure that the correct current injection and voltage measurement paths were selected.

### 3.6 Application of Engineering Knowledge

Engineering knowledge gained from undergraduate studies was applied during the hardware testing activities. Concepts related to Ohm's law, electronic circuits, analogue switching, current sources, voltage measurement, digital control signals, and measurement systems were applied to understand and analyze the test results. The relationship between the load resistance and measured voltage was considered when evaluating the behavior of the Howland Current Pump. Knowledge of digital control and analogue switching was applied when testing the ADG1408 multiplexer and interpreting the outputs obtained for different selection states.

### 3.7 Quality Assurance Practices

Quality assurance was considered by testing the individual circuit sections before their integration into the complete IPG system. The Howland Current Pump was tested using different load resistance values to verify its output behavior under varying conditions. The ADG1408 multiplexer was tested using multiple control-pin configurations to confirm the correct selection of individual channels. The outputs were observed using the NI Virtual Bench, and the measured responses were documented for comparison. These procedures helped to identify potential hardware issues before the circuits were incorporated into the complete multi-grid electrode system.

### 3.8 Health, Safety and Professional Practices

Appropriate laboratory safety practices were followed during the hardware testing activities. Care was taken when connecting power supplies, test equipment, resistive loads, and measurement probes to the circuits. The test connections were checked before applying the required signals to avoid incorrect connections and possible damage to the hardware. The NI Virtual Bench and other laboratory equipment were operated according to the required testing procedures. Test observations and results were documented to maintain proper technical records.

### 3.9 Experience Gained

Practical experience was gained in testing and validating electronic circuits used in a biomedical measurement system. Experience was gained in evaluating the performance of a Howland Current Pump under different load conditions and in verifying the switching operation of an ADG1408-based multiplexer. The importance of testing individual circuit blocks before system integration was understood through these activities. Experience was also gained in using the NI Virtual Bench for applying test signals and observing circuit responses. The relationship between circuit-level testing and the reliability of the complete IPG system was further understood.

## Chapter 4: Firmware for MUX Control

### 4.1 Introduction

Firmware development was carried out to automate the electrode switching process in the Impedance Plethysmography (IPG) measurement system. The firmware was developed in C++ for the ESP32 microcontroller to control the multiplexer circuits connected to the 16-electrode grid system. The electrodes were arranged in a 4 × 4 matrix, with the first row assigned to I+, the second row to V+, the third row to V−, and the fourth row to I−. The firmware was developed to control different electrode switching configurations required for IPG measurements, including vertical, diagonal, and off-diagonal configurations. Before connecting the firmware to the actual hardware, the switching logic was verified using 16 LEDs, with each LED representing one electrode. This chapter describes the firmware development, electrode switching arrangement, verification of the switching logic, practical issues encountered, and the experience gained during the development process.

### 4.2 IPG Electrode Configuration

The IPG measurement system uses a 16-electrode grid arranged in a 4 × 4 matrix. The four rows of the electrode matrix are assigned according to their function in the IPG measurement system. The first row is assigned to I+, the second row to V+, the third row to V−, and the fourth row to I−. This arrangement allows different combinations of current injection and voltage measurement paths to be selected through the multiplexer circuits.

The electrode arrangement provides multiple possible configurations for investigating suitable electrode positions for IPG measurements. The firmware was therefore developed to automate the selection of these electrode paths instead of requiring manual switching.

### 4.3 Firmware Development for MUX Control

The multiplexer control firmware was developed in C++ using the ESP32 microcontroller. The main function of the firmware was to generate the required control signals for the multiplexer circuits so that different electrode combinations could be selected automatically.

#### 4.3.1 Multiplexer Control Logic

The firmware controls the multiplexer selection inputs according to the required electrode configuration. The control logic was developed to select the required electrode paths for current injection and voltage measurement. The switching sequence was arranged to support vertical, diagonal, and off-diagonal electrode configurations.

#### 4.3.2 Vertical Electrode Switching

The firmware was configured to perform vertical electrode switching within the 4 × 4 electrode matrix. The required multiplexer control signals were generated to select the corresponding electrode combinations along the vertical direction. This configuration provided one of the electrode arrangements required for IPG data acquisition.

#### 4.3.3 Diagonal Electrode Switching

The firmware was also developed to select diagonal electrode configurations. The multiplexer control signals were changed according to the required electrode positions so that the corresponding diagonal paths could be selected. This allowed different electrode arrangements to be evaluated during the IPG measurement process.

#### 4.3.4 Off-Diagonal Electrode Switching

In addition to vertical and diagonal configurations, the firmware was developed to perform off-diagonal electrode switching. The required selection sequence was implemented to provide alternative current injection and voltage measurement paths within the electrode matrix.

### 4.4 Verification of MUX Switching Logic Using LEDs

Before integrating the firmware with the actual multiplexer hardware, the switching logic was verified using 16 LEDs. Each LED represented one electrode in the 4 × 4 electrode matrix. The LEDs provided a visual indication of the electrode selected by the firmware and allowed the switching sequence to be checked without directly connecting the firmware to the complete IPG hardware.

#### 4.4.1 LED-Based Verification of S1 Configuration

The first switching configuration was tested by applying the required firmware control signals for the S1 configuration. The corresponding LEDs were observed to verify whether the intended electrode selection was produced by the firmware. The LED-based verification of the MUX logic for the S1 configuration is shown in Figure 4.1.

<p align="center">
  <img src="images/figure-4-1-testing-mux-logic-s1-configuration-leds.jpeg" alt="Figure 4.1: Testing of MUX Logic for S1 Configuration Using LEDs" width="640">
  <br>
  <em>Figure 4.1: Testing of MUX Logic for S1 Configuration Using LEDs</em>
</p>

As shown in Figure 4.1, the LEDs provided a visual representation of the selected electrode paths. This verification confirmed that the implemented multiplexer control logic produced the expected switching behavior for the tested configuration before the firmware was integrated with the actual hardware.

### 4.5 Practical Issues Identified During Firmware Development

The development of the MUX control firmware required careful consideration of the relationship between the software control signals and the physical electrode arrangement. The correct electrode had to be selected according to the required IPG configuration, and the switching sequence had to correspond to the intended current injection and voltage measurement paths. Therefore, the switching logic was verified using LEDs before connecting it to the actual multiplexer hardware.

### 4.6 Application of Engineering Knowledge

Engineering knowledge related to embedded systems, digital electronics, C++ programming, microcontroller programming, and digital control logic was applied during the firmware development. The relationship between software-generated control signals and hardware switching behaviour was considered when developing the MUX control logic. Knowledge of matrix arrangements and digital control signals was also applied to implement the required electrode selection configurations.

### 4.7 Quality Assurance Practices

The firmware switching logic was verified before integration with the actual IPG hardware. A 16-LED test arrangement was used to represent the 16 electrodes and provide a visual indication of the selected electrode paths. The vertical, diagonal, and off-diagonal switching sequences were checked to ensure that the required electrode configurations were correctly generated. This preliminary verification reduced the possibility of incorrect switching during subsequent hardware integration.

### 4.8 Health, Safety and Professional Practices

The firmware was initially tested using LEDs before being connected to the actual multiplexer and IPG hardware. This approach reduced the risk of applying incorrect control signals to the hardware during the initial development stage. The firmware and switching logic were developed and tested systematically, and the observed behaviour was checked before proceeding to further hardware integration.

### 4.9 Experience Gained

Practical experience was gained in developing embedded firmware for controlling multiplexer circuits in a biomedical measurement system. Experience was gained in programming the ESP32 using C++ and translating the required electrode configurations into digital switching logic. The importance of verifying firmware using a simplified hardware setup before integration with the complete system was understood through the LED-based testing. Experience was also gained in relating the software control sequence to the physical electrode arrangement and the requirements of IPG current injection and voltage measurement.

## Chapter 5: Results and Analysis for Grid Electrode Conference Paper

### 5.1 Introduction

Software-based signal processing and analysis were carried out to evaluate the performance of the grid electrode configurations developed for the Impedance Plethysmography (IPG) system. The acquired measurement data were initially converted from **LabVIEW Measurement (.lvm)** files into **Comma-Separated Values (.csv)** files using Python in Visual Studio Code. The processed data were then analysed through signal cycle segmentation, band-pass filtering, average peak-to-peak amplitude calculation, Power Spectral Density (PSD)-based band power estimation, and Coefficient of Variation (COV) calculation. These parameters were used to characterize the acquired IPG signals and compare the performance of different electrode configurations. The analysis contributed to the identification of a suitable electrode configuration for radial artery measurements and supported the results presented in the grid electrode conference paper. This chapter describes the data processing procedure, signal analysis methods, evaluation parameters, and the obtained results.

### 5.2 Conversion of Acquired Data

The measurement data obtained during the IPG experiments were initially stored in **.lvm format**. Since further signal processing and analysis were performed using Python, the acquired files were converted into **.csv format**. Python scripts were developed and executed using Visual Studio Code to read the measurement files and generate corresponding CSV files containing the acquired signal data. The converted data provided a convenient format for subsequent signal processing and analysis.

### 5.3 IPG Signal Processing

The converted IPG data were processed to extract the characteristics required for evaluating the different electrode configurations. The processing included signal cycle segmentation, filtering, amplitude analysis, frequency-domain analysis, and statistical evaluation.

#### 5.3.1 Signal Cycle Segmentation

The acquired IPG signal was divided into individual signal cycles to facilitate the analysis of the variations occurring within the measurement signal. Cycle segmentation allowed the characteristics of repeated signal patterns to be analysed separately and subsequently used to calculate representative signal parameters.

#### 5.3.2 Band-Pass Filtering

A band-pass filter was applied to the acquired IPG signal to reduce unwanted low-frequency baseline variations and higher-frequency noise. The filter cutoff frequencies were selected as **0.3 Hz and 10 Hz**. The filtered signal was subsequently used for the amplitude and frequency-domain analyses.

### 5.4 Signal Quality Analysis

Different signal characteristics were evaluated to compare the acquired IPG signals from the electrode configurations. The main parameters considered were **average peak-to-peak amplitude, band power, and Coefficient of Variation (COV)**.

#### 5.4.1 Average Peak-to-Peak Amplitude

The peak-to-peak amplitude was calculated for the segmented signal cycles by determining the difference between the maximum and minimum signal values within each cycle. The average peak-to-peak amplitude was then obtained from the individual cycles. This parameter was used to evaluate the amplitude of the IPG signal obtained from each electrode configuration.

#### 5.4.2 Power Spectral Density and Band Power

Power Spectral Density (PSD) analysis was performed to investigate the distribution of signal power over frequency. The power contained within the selected frequency band was estimated from the PSD of the processed signal. Band power was considered as one of the parameters for evaluating the characteristics of the IPG signals obtained from different electrode configurations.

#### 5.4.3 Coefficient of Variation

The **Coefficient of Variation (COV)** was calculated to evaluate the relative variation of the measured signal characteristics. The parameter provided a normalized measure of variation and was used together with the average peak-to-peak amplitude and band power to compare the different electrode configurations.

### 5.5 Analysis of Grid Electrode Configurations

The processed signal parameters were used to compare the performance of the different grid electrode configurations investigated during the experiments. The average peak-to-peak amplitude, COV, and band power were considered together to evaluate the characteristics of the measured IPG signals. The analysis was performed for the radial measurement, and the resulting parameters were used to identify the configuration that provided the required signal characteristics.

### 5.6 Results for Radial Measurement

The results obtained from the different electrode configurations were analysed based on the calculated signal parameters. Among the configurations investigated for the radial measurement, the **Channel 3 configuration** produced the selected radial output based on the considered average peak-to-peak amplitude, COV, and band power parameters. The corresponding result is presented in **Figure 5.1**.

<p align="center">
  <img src="images/figure-5-1-selected-radial-output-from-channel-3-configuration.png" alt="Figure 5.1: Selected Radial Output from Channel 3 Configuration Based on Average Peak-to-Peak Amplitude, COV, and Band Power" width="640">
  <br>
  <em>Figure 5.1: Selected Radial Output from Channel 3 Configuration Based on Average Peak-to-Peak Amplitude, COV, and Band Power</em>
</p>

As shown in **Figure 5.1**, the Channel 3 configuration was identified from the analysis based on the combined consideration of the **average peak-to-peak amplitude, COV, and band power**. These parameters provided quantitative measures for evaluating the characteristics of the acquired radial IPG signal. The obtained analysis was used as part of the results presented in the grid electrode conference paper.

### 5.7 Practical Issues Identified During Signal Analysis

Several practical considerations were encountered during the signal analysis process. The acquired data were initially available in a format that required conversion before they could be conveniently processed using Python. Appropriate signal segmentation was also required to obtain meaningful individual cycles for analysis. In addition, filtering parameters had to be selected to reduce unwanted signal components while retaining the relevant characteristics of the IPG waveform. The comparison of different electrode configurations also required consistent processing and evaluation procedures.

### 5.8 Application of Engineering Knowledge

Engineering knowledge related to **signals and systems, digital signal processing, biomedical instrumentation, statistics, and programming** was applied during the analysis. Knowledge of filtering was used to process the acquired IPG signals, while frequency-domain analysis was applied through PSD estimation. Statistical analysis was used to calculate the COV and compare the variation of the signal characteristics. Python programming skills were applied to automate the data conversion and signal-processing procedures.

### 5.9 Quality Assurance Practices

Consistent signal-processing procedures were applied to the acquired datasets to ensure that the different electrode configurations were evaluated using the same analysis parameters. The converted data were checked before processing, and the filtering and segmentation procedures were applied consistently. Multiple signal characteristics, including average peak-to-peak amplitude, band power, and COV, were considered rather than relying on a single parameter. This approach provided a structured method for evaluating the performance of the grid electrode configurations.

### 5.10 Professional Practices

The acquired experimental data and analysis results were handled systematically during the preparation of the conference paper. The data-processing procedures and calculated parameters were documented to maintain traceability between the experimental measurements and the reported results. Python scripts used for data conversion and analysis were maintained as part of the technical work carried out during the training.

### 5.11 Experience Gained

Practical experience was gained in processing and analyzing biomedical signals using Python. Experience was gained in converting experimental data, segmenting signal cycles, applying digital filtering, and evaluating signal characteristics in both time and frequency domains. The importance of using consistent analysis procedures when comparing different electrode configurations was understood through the work. Experience was also gained in interpreting quantitative signal parameters and presenting experimental findings for a technical conference paper.

## Chapter 6: Evaluation of AD630 as Modulator and Demodulator for AFE

### 6.1 Introduction

The **AD630 balanced modulator/demodulator** was evaluated as part of the Analog Front End (AFE) development for the custom biomedical measurement board. The purpose of the testing was to investigate the operation of the AD630 as a modulator and demodulator and to determine its suitability for processing the IPG signal. The testing included applying a known low-frequency input signal to the AD630, observing the response obtained from radial artery measurements, and evaluating the output under different carrier signals. Both square-wave and sine-wave carrier signals were investigated at a frequency of **100 kHz**. The voltage measurement polarity was also interchanged during the radial artery measurement to observe its effect on the resulting signal. This chapter describes the AD630 testing procedures, the observed signal responses, practical considerations, and the engineering knowledge applied during the evaluation.

### 6.2 AD630 as a Modulator

The initial evaluation was carried out to verify the operation of the AD630 as a balanced modulator. A known **10 Hz, 3 Vpp input signal** was applied to the AD630 and the resulting output was observed. This test was performed to confirm the basic modulation behaviour of the IC before it was used with the biomedical signal-processing circuitry. The corresponding test result is shown in **Figure 6.1**.

<p align="center">
  <img src="images/figure-6-1-ad630-operation-as-modulator-10-hz-3.jpeg" alt="Figure 6.1: AD630 Operation as a Modulator with a 10 Hz, 3 Vpp Input Signal" width="462">
  <br>
  <em>Figure 6.1: AD630 Operation as a Modulator with a 10 Hz, 3 Vpp Input Signal</em>
</p>

As shown in **Figure 6.1**, the output response of the AD630 was observed when the known 10 Hz input signal was applied. The test provided an initial verification of the modulator operation and established a reference for the subsequent AFE testing.

### 6.3 AD630 Testing with Radial Artery Signal

After the basic modulator test, the AD630 was evaluated using the signal obtained from the radial artery measurement setup. The voltage measurement path was connected according to the intended AFE configuration, and the resulting output was observed. This test was performed to investigate the response of the AD630 when processing the actual biomedical signal.

#### 6.3.1 Radial Artery Measurement with V+ − V− Configuration

The first radial artery measurement was performed using the voltage difference between **V+ and V−**. The resulting signal was observed at the output of the AD630. The measured radial artery output is presented in **Figure 6.2**.

<p align="center">
  <img src="images/figure-6-2-radial-artery-output-ad630-vplus-minus-vminus.jpeg" alt="Figure 6.2: Radial Artery Output Using AD630 with V+ − V− Voltage Measurement" width="640">
  <br>
  <em>Figure 6.2: Radial Artery Output Using AD630 with V+ − V− Voltage Measurement</em>
</p>

As shown in **Figure 6.2**, the radial artery signal obtained using the V+ − V− voltage measurement configuration was observed at the AD630 output. This measurement was used to evaluate the response of the AFE when the voltage probes were connected according to the original polarity.

#### 6.3.2 Radial Artery Measurement with Interchanged Voltage Probes

A second radial artery measurement was performed by interchanging the voltage probes so that the voltage difference was measured in the opposite direction, corresponding to the **V− − V+** configuration. The purpose of this test was to observe the effect of reversing the voltage measurement polarity on the AD630 output. The resulting signal is shown in **Figure 6.3**.

<p align="center">
  <img src="images/figure-6-3-radial-artery-output-ad630-vminus-minus-vplus.jpeg" alt="Figure 6.3: Radial Artery Output Using AD630 with V− − V+ Voltage Measurement" width="640">
  <br>
  <em>Figure 6.3: Radial Artery Output Using AD630 with V− − V+ Voltage Measurement</em>
</p>

As shown in **Figure 6.3**, the radial artery output was observed after the voltage probes were interchanged. Comparing the two measurement configurations provided an opportunity to examine the effect of voltage polarity on the measured output of the AD630-based AFE.

### 6.4 AD630 Testing with Different Carrier Signals

Further testing was performed to evaluate the response of the AD630 under different carrier signal waveforms. A carrier frequency of **100 kHz** was selected, and both square-wave and sine-wave carrier signals were applied. The resulting outputs were observed and compared to investigate the response of the AD630 to different carrier waveforms.

#### 6.4.1 100 kHz Square-Wave Carrier

The AD630 was first tested using a **100 kHz square-wave signal** as the carrier. The resulting AD630 output was observed using the measurement equipment. The corresponding output is presented in **Figure 6.4**.

<p align="center">
  <img src="images/figure-6-4-ad630-output-100-khz-squarewave-carrier-signal.png" alt="Figure 6.4: AD630 Output with a 100 kHz Square-Wave Carrier Signal" width="532">
  <br>
  <em>Figure 6.4: AD630 Output with a 100 kHz Square-Wave Carrier Signal</em>
</p>

As shown in **Figure 6.4**, the output response of the AD630 was observed when the 100 kHz square-wave signal was applied as the carrier. This test provided information about the behavior of the modulator/demodulator when operated with a non-sinusoidal carrier.

#### 6.4.2 100 kHz Sine-Wave Carrier

The carrier waveform was subsequently changed from a square wave to a **100 kHz sine wave** while maintaining the same carrier frequency. The AD630 output was then observed under the new carrier condition. The resulting waveform is presented in **Figure 6.5**.

<p align="center">
  <img src="images/figure-6-5-ad630-output-100-khz-sinewave-carrier-signal.png" alt="Figure 6.5: AD630 Output with a 100 kHz Sine-Wave Carrier Signal" width="532">
  <br>
  <em>Figure 6.5: AD630 Output with a 100 kHz Sine-Wave Carrier Signal</em>
</p>

As shown in **Figure 6.5**, the output response was obtained when the 100 kHz sine-wave signal was used as the carrier. The response was compared with the output obtained using the square-wave carrier to investigate the effect of carrier waveform on the AD630 output.

### 6.5 Comparison of AD630 Test Conditions

The AD630 was evaluated under several test conditions to understand its behaviour within the proposed AFE. Initially, a known 10 Hz, 3 Vpp signal was used to verify the basic modulation operation. The device was subsequently tested using radial artery signals with two opposite voltage measurement polarities. Finally, 100 kHz square-wave and sine-wave carrier signals were applied to investigate the response under different carrier waveforms. These tests provided practical information for assessing the suitability of the AD630 for the intended AFE configuration.

### 6.6 Practical Issues Identified During Testing

Several practical considerations were identified during the AD630 evaluation. The polarity of the voltage measurement path influenced the observed output, and therefore the probe connections had to be carefully checked during the radial artery measurements. The carrier waveform also affected the observed output, requiring separate testing with square-wave and sine-wave signals. Appropriate test conditions had to be maintained while changing the carrier signal to allow meaningful comparison between the observed responses.

### 6.7 Application of Engineering Knowledge

Engineering knowledge related to analogue electronics, modulation, demodulation, signal conditioning, biomedical instrumentation, and signal measurement was applied during the AD630 evaluation. The principles of balanced modulation and carrier-based signal processing were used to understand the observed output waveforms. Knowledge of differential voltage measurement was applied when the V+ − V− and V− − V+ configurations were tested. The behaviour of different carrier waveforms was also analysed based on the principles of analogue signal processing.

### 6.8 Quality Assurance Practices

The AD630 was tested progressively, beginning with a known input signal before being evaluated using the actual radial artery measurement setup. Different voltage polarities and carrier waveforms were tested separately to identify their effects on the output. The observed waveforms were recorded for comparison between the different test conditions. This systematic approach allowed the behaviour of the AD630 to be examined before its further implementation in the AFE.

### 6.9 Health, Safety and Professional Practices

Appropriate laboratory practices were followed during the testing of the AD630 and the AFE circuitry. Test connections were checked before signals were applied to the circuit, and care was taken when working with the signal generator, power supplies, and measurement equipment. The radial artery measurements were performed using the established experimental setup, and the acquired signals were handled systematically during the evaluation.

### 6.10 Experience Gained

Practical experience was gained in evaluating an analogue integrated circuit for use in a biomedical signal-processing application. Experience was gained in testing the AD630 as a modulator and demodulator using known electrical signals and experimentally acquired radial artery signals. The effect of reversing the differential voltage measurement polarity was understood through practical testing. Experience was also gained in evaluating the response of the circuit to different carrier waveforms and in relating the observed waveforms to the underlying principles of analogue modulation and demodulation.

## Chapter 7: Bipolar and Tetrapolar Comparison Using MAX30009 Evaluation Kit

### 7.2 Python-Based Data Analysis

The measurement data obtained from the MAX30009 Evaluation Kit were processed using a Python script in Visual Studio Code. The script was used to analyse the acquired measurements and generate graphical representations of the resistance and reactance obtained from the bipolar and tetrapolar configurations. Separate plots were generated for each artery and for each electrical parameter to facilitate comparison between the two measurement configurations.

### 7.3 Radial Artery Measurements

The radial artery measurements were analyzed using both tetrapolar and bipolar configurations. Resistance and reactance were evaluated separately to investigate the electrical characteristics obtained from the two measurement methods.

#### 7.3.1 Radial Artery Resistance

The resistance obtained from the radial artery measurements was analyzed for both tetrapolar and bipolar configurations. The tetrapolar resistance result is presented in **Figure 7.1**, while the corresponding bipolar result is presented in **Figure 7.2**.

<p align="center">
  <img src="images/figure-7-1-tetrapolar-radial-artery-resistance-ohm.jpeg" alt="Figure 7.1: MAX30009 Evaluation Kit Tetrapolar Results for Radial Artery Resistance (Ω)" width="588">
  <br>
  <em>Figure 7.1: MAX30009 Evaluation Kit Tetrapolar Results for Radial Artery Resistance (Ω)</em>
</p>

Figure 7.1 presents the radial artery resistance obtained using the tetrapolar measurement configuration.

<p align="center">
  <img src="images/figure-7-2-bipolar-radial-artery-resistance-ohm.jpeg" alt="Figure 7.2: MAX30009 Evaluation Kit Bipolar Results for Radial Artery Resistance (Ω)" width="409">
  <br>
  <em>Figure 7.2: MAX30009 Evaluation Kit Bipolar Results for Radial Artery Resistance (Ω)</em>
</p>

Figure 7.2 presents the radial artery resistance obtained using the bipolar measurement configuration. The two results were considered together to compare the resistance characteristics obtained from the two measurement arrangements.

#### 7.3.2 Radial Artery Reactance

The reactance of the radial artery measurement was subsequently analyzed using both configurations. The tetrapolar result is shown in **Figure 7.3**, while the bipolar result is shown in **Figure 7.4**.

<p align="center">
  <img src="images/figure-7-3-tetrapolar-radial-artery-reactance-ohm.jpeg" alt="Figure 7.3: MAX30009 Evaluation Kit Tetrapolar Results for Radial Artery Reactance (Ω)" width="445">
  <br>
  <em>Figure 7.3: MAX30009 Evaluation Kit Tetrapolar Results for Radial Artery Reactance (Ω)</em>
</p>

Figure 7.3 presents the radial artery reactance obtained using the tetrapolar configuration.

<p align="center">
  <img src="images/figure-7-4-bipolar-radial-artery-reactance-ohm.jpeg" alt="Figure 7.4: MAX30009 Evaluation Kit Bipolar Results for Radial Artery Reactance (Ω)" width="387">
  <br>
  <em>Figure 7.4: MAX30009 Evaluation Kit Bipolar Results for Radial Artery Reactance (Ω)</em>
</p>

Figure 7.4 presents the radial artery reactance obtained using the bipolar configuration. The results were considered together to examine the difference in reactance measurements between the two configurations.

### 7.4 Carotid Artery Measurements

The same analysis procedure was applied to the **carotid artery measurements**. Resistance and reactance were evaluated separately for the tetrapolar and bipolar configurations.

#### 7.4.1 Carotid Artery Resistance

The resistance obtained from the carotid artery was analysed for both measurement configurations. The tetrapolar resistance result is shown in **Figure 7.5**, and the bipolar resistance result is shown in **Figure 7.6**.

<p align="center">
  <img src="images/figure-7-5-tetrapolar-carotid-artery-resistance-ohm.jpeg" alt="Figure 7.5: MAX30009 Evaluation Kit Tetrapolar Results for Carotid Artery Resistance (Ω)" width="534">
  <br>
  <em>Figure 7.5: MAX30009 Evaluation Kit Tetrapolar Results for Carotid Artery Resistance (Ω)</em>
</p>

Figure 7.5 presents the carotid artery resistance measured using the tetrapolar configuration.

<p align="center">
  <img src="images/figure-7-6-bipolar-carotid-artery-resistance-ohm.jpeg" alt="Figure 7.6: MAX30009 Evaluation Kit Bipolar Results for Carotid Artery Resistance (Ω)" width="427">
  <br>
  <em>Figure 7.6: MAX30009 Evaluation Kit Bipolar Results for Carotid Artery Resistance (Ω)</em>
</p>

Figure 7.6 presents the carotid artery resistance measured using the bipolar configuration. The two results were compared to examine the resistance characteristics obtained using the different measurement arrangements.

#### 7.4.2 Carotid Artery Reactance

The reactance obtained from the carotid artery measurements was also analysed for both configurations. The tetrapolar and bipolar results are presented in **Figures 7.7 and 7.8**, respectively.

<p align="center">
  <img src="images/figure-7-7-tetrapolar-carotid-artery-reactance-ohm.jpeg" alt="Figure 7.7: MAX30009 Evaluation Kit Tetrapolar Results for Carotid Artery Reactance (Ω)" width="510">
  <br>
  <em>Figure 7.7: MAX30009 Evaluation Kit Tetrapolar Results for Carotid Artery Reactance (Ω)</em>
</p>

Figure 7.7 presents the carotid artery reactance obtained using the tetrapolar configuration.

<p align="center">
  <img src="images/figure-7-8-bipolar-carotid-artery-reactance-ohm.jpeg" alt="Figure 7.8: MAX30009 Evaluation Kit Bipolar Results for Carotid Artery Reactance (Ω)" width="528">
  <br>
  <em>Figure 7.8: MAX30009 Evaluation Kit Bipolar Results for Carotid Artery Reactance (Ω)</em>
</p>

Figure 7.8 presents the carotid artery reactance obtained using the bipolar configuration. The results were used to compare the reactance characteristics obtained from the two measurement configurations.

### 7.5 Brachial Artery Measurements

The analysis was further extended to measurements obtained from the **brachial artery**. As with the radial and carotid measurements, resistance and reactance were evaluated using both tetrapolar and bipolar configurations.

#### 7.5.1 Brachial Artery Resistance

The resistance obtained from the brachial artery was analysed for the two measurement configurations. The tetrapolar result is presented in **Figure 7.9**, while the bipolar result is presented in **Figure 7.10**.

<p align="center">
  <img src="images/figure-7-9-tetrapolar-brachial-artery-resistance-ohm.jpeg" alt="Figure 7.9: MAX30009 Evaluation Kit Tetrapolar Results for Brachial Artery Resistance (Ω)" width="445">
  <br>
  <em>Figure 7.9: MAX30009 Evaluation Kit Tetrapolar Results for Brachial Artery Resistance (Ω)</em>
</p>

Figure 7.9 presents the brachial artery resistance obtained using the tetrapolar configuration.

<p align="center">
  <img src="images/figure-7-10-bipolar-brachial-artery-resistance-ohm.jpeg" alt="Figure 7.10: MAX30009 Evaluation Kit Bipolar Results for Brachial Artery Resistance (Ω)" width="429">
  <br>
  <em>Figure 7.10: MAX30009 Evaluation Kit Bipolar Results for Brachial Artery Resistance (Ω)</em>
</p>

Figure 7.10 presents the brachial artery resistance obtained using the bipolar configuration. The two results were considered together to examine the resistance characteristics of the brachial artery under the two measurement arrangements.

#### 7.5.2 Brachial Artery Reactance

The reactance obtained from the brachial artery was also analysed using the tetrapolar and bipolar configurations. The corresponding results are presented in **Figures 7.11 and 7.12**.

<p align="center">
  <img src="images/figure-7-11-tetrapolar-brachial-artery-reactance-ohm.jpeg" alt="Figure 7.11: MAX30009 Evaluation Kit Tetrapolar Results for Brachial Artery Reactance (Ω)" width="435">
  <br>
  <em>Figure 7.11: MAX30009 Evaluation Kit Tetrapolar Results for Brachial Artery Reactance (Ω)</em>
</p>

Figure 7.11 presents the brachial artery reactance obtained using the tetrapolar configuration.

<p align="center">
  <img src="images/figure-7-12-bipolar-brachial-artery-reactance-ohm.jpeg" alt="Figure 7.12: MAX30009 Evaluation Kit Bipolar Results for Brachial Artery Reactance (Ω)" width="447">
  <br>
  <em>Figure 7.12: MAX30009 Evaluation Kit Bipolar Results for Brachial Artery Reactance (Ω)</em>
</p>

Figure 7.12 presents the brachial artery reactance obtained using the bipolar configuration. The result was considered together with the tetrapolar measurement to examine the difference between the two configurations.

### 7.6 Comparison of Bipolar and Tetrapolar Measurements

The resistance and reactance results obtained from the radial, carotid, and brachial arteries were compared between the bipolar and tetrapolar configurations. The Python-based analysis provided a consistent method for visualizing the measurements obtained from each configuration. The comparison was performed separately for resistance and reactance at each arterial site, allowing the measured electrical characteristics to be examined systematically.

### 7.7 Practical Issues Identified During Analysis

Several practical considerations were encountered during the processing and comparison of the measurement data. The results obtained from different arterial locations had to be analysed separately to maintain consistency in the comparison. The bipolar and tetrapolar measurements also had to be processed using the same analysis procedure so that the resulting plots could be compared appropriately. Care was taken when organizing the measurement data and generating the corresponding graphical results using the Python script.

### 7.8 Application of Engineering Knowledge

Engineering knowledge related to **biomedical instrumentation, electrical impedance measurements, Python programming, data analysis, and signal processing** was applied during this work. The concepts of bipolar and tetrapolar measurement arrangements were applied when analysing the acquired data. Python programming was used to process the measurement results and generate graphical representations of resistance and reactance. Knowledge of electrical impedance was also applied when interpreting the measured resistance and reactance parameters.

### 7.9 Quality Assurance Practices

A consistent Python-based analysis procedure was used for the bipolar and tetrapolar measurement data. The resistance and reactance results were processed separately for each arterial site, and the corresponding plots were generated for comparison. The measurement configurations and artery locations were clearly identified when organizing the results to reduce the possibility of mixing data between different test conditions. The graphical results were reviewed after processing to ensure that the generated plots corresponded to the intended measurement configurations.

### 7.10 Health, Safety and Professional Practices

Appropriate laboratory practices were followed during the acquisition and analysis of the arterial measurement data. The MAX30009 Evaluation Kit and associated measurement equipment were operated according to the established experimental procedures. Care was taken when conducting measurements on the different arterial sites. The acquired data were organized systematically, and the analysis procedures were documented to maintain traceability between the experimental measurements and the generated results.

### 7.11 Experience Gained

Practical experience was gained in evaluating biomedical impedance measurements using different electrode configurations. Experience was gained in analyzing resistance and reactance measurements obtained from radial, carotid, and brachial artery sites. The use of Python for processing experimental data and generating comparative plots was further developed. The differences between bipolar and tetrapolar measurement arrangements were also examined through practical measurements using the MAX30009 Evaluation Kit. Experience was gained in organizing experimental results systematically and presenting them in a form suitable for technical analysis.
