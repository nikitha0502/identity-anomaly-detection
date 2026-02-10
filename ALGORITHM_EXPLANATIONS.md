# 🤖 ML Algorithms Explained - How Each Algorithm Works

## 🎯 Overview

Our system uses **4 different ML algorithms** that work together as an **ensemble** to detect anomalies:

1. **Isolation Forest** 🌲
2. **One-Class SVM** 🎯
3. **Local Outlier Factor (LOF)** 📍
4. **Gaussian Mixture Model** 📊

Each algorithm has a different approach to finding anomalies. By combining them, we get better accuracy!

---

## 1️⃣ Isolation Forest 🌲

### 🤔 What It Does:
Finds anomalies by **isolating** unusual data points using random decision trees.

### 🎯 Core Idea:
**"Anomalies are easier to isolate than normal points"**

Think of it like finding a red ball in a box of blue balls:
- **Normal (blue balls)**: Hard to isolate - surrounded by other blue balls
- **Anomaly (red ball)**: Easy to isolate - stands out immediately

### 📊 How It Works:

#### Step 1: Build Random Trees
```
Start with all data points
    ↓
Randomly pick a feature (e.g., "login hour")
    ↓
Randomly pick a split value (e.g., hour = 15)
    ↓
Split data: Left (hour < 15) | Right (hour ≥ 15)
    ↓
Repeat until each point is isolated
```

#### Step 2: Measure Path Length
```
Normal Point:
├─ Split 1: hour < 15
├─ Split 2: location = NY
├─ Split 3: device = laptop
├─ Split 4: resource = email
├─ Split 5: success = true
└─ Split 6: ISOLATED (6 splits needed)

Anomaly Point:
├─ Split 1: hour < 15
└─ Split 2: ISOLATED (2 splits needed!)
```

**Anomaly Score** = Average path length across all trees
- **Short path** = Easy to isolate = **ANOMALY** 🚨
- **Long path** = Hard to isolate = **NORMAL** ✅

### 🎓 Example:

**Training Data** (Normal logins):
```
User: john.doe, Hour: 9,  Location: NY, Device: laptop
User: john.doe, Hour: 10, Location: NY, Device: laptop
User: john.doe, Hour: 11, Location: NY, Device: laptop
User: john.doe, Hour: 14, Location: NY, Device: laptop
User: john.doe, Hour: 15, Location: NY, Device: laptop
```

**Test Case 1** (Normal):
```
User: john.doe, Hour: 10, Location: NY, Device: laptop
→ Needs 6 splits to isolate (similar to training data)
→ Score: -0.2 (negative = normal)
→ Prediction: NORMAL ✅
```

**Test Case 2** (Anomaly):
```
User: john.doe, Hour: 3, Location: Moscow, Device: unknown
→ Needs 2 splits to isolate (very different!)
→ Score: 0.8 (positive = anomaly)
→ Prediction: ANOMALY 🚨
```

### ⚙️ Parameters:
```python
IsolationForest(
    contamination=0.1,    # Expect 10% anomalies
    n_estimators=100,     # Build 100 trees
    random_state=42       # Reproducible results
)
```

### ✅ Strengths:
- Fast training and prediction
- Works well with high-dimensional data
- No assumptions about data distribution
- Good for outlier detection

### ❌ Weaknesses:
- May miss subtle anomalies
- Sensitive to contamination parameter
- Random nature (needs multiple trees)

---

## 2️⃣ One-Class SVM 🎯

### 🤔 What It Does:
Learns a **boundary** around normal data. Anything outside = anomaly.

### 🎯 Core Idea:
**"Draw a fence around normal behavior"**

Think of it like a security perimeter:
- **Inside fence** = Normal (authorized)
- **Outside fence** = Anomaly (unauthorized)

### 📊 How It Works:

#### Step 1: Map Data to High-Dimensional Space
```
Original Features:
- Hour: 10
- Location: NY
- Device: laptop

↓ (Kernel Transformation)

High-Dimensional Space:
- Feature 1: 0.234
- Feature 2: 0.891
- Feature 3: -0.456
- ... (many more dimensions)
```

#### Step 2: Find Optimal Boundary
```
        Normal Data
    ╔═══════════════╗
    ║   •  •  •    ║  ← Boundary (hyperplane)
    ║  •  •  •  •  ║
    ║   •  •  •    ║
    ╚═══════════════╝
         ↑
    Maximize margin
    
    •  ← Anomaly (outside boundary)
```

#### Step 3: Classify New Points
```
New Point
    ↓
Calculate distance to boundary
    ↓
Inside boundary? → NORMAL ✅
Outside boundary? → ANOMALY 🚨
```

### 🎓 Example:

**Training Data** (Normal logins):
```
Points in 2D space:
(9, NY)  → (0.2, 0.3)
(10, NY) → (0.3, 0.3)
(11, NY) → (0.4, 0.3)
(14, NY) → (0.7, 0.3)

SVM draws boundary around these points
```

**Test Case 1** (Normal):
```
(10, NY) → (0.3, 0.3)
Distance to boundary: -0.5 (inside)
→ Prediction: NORMAL ✅
```

**Test Case 2** (Anomaly):
```
(3, Moscow) → (0.9, 0.9)
Distance to boundary: 0.8 (outside)
→ Prediction: ANOMALY 🚨
```

### ⚙️ Parameters:
```python
OneClassSVM(
    kernel='rbf',      # Radial Basis Function kernel
    gamma='scale',     # Kernel coefficient
    nu=0.1            # Upper bound on anomalies (10%)
)
```

### ✅ Strengths:
- Effective boundary learning
- Works well with complex patterns
- Robust to outliers during training
- Good theoretical foundation

### ❌ Weaknesses:
- Slow on large datasets
- Sensitive to kernel choice
- Requires parameter tuning
- Memory intensive

---

## 3️⃣ Local Outlier Factor (LOF) 📍

### 🤔 What It Does:
Compares each point's **density** to its neighbors. Low density = anomaly.

### 🎯 Core Idea:
**"Anomalies are lonely - they have fewer neighbors"**

Think of it like a party:
- **Normal person** = Surrounded by friends (high density)
- **Anomaly person** = Standing alone in corner (low density)

### 📊 How It Works:

#### Step 1: Find K Nearest Neighbors
```
For each point, find 20 closest neighbors

Point A (Normal):
  •  •  •
 • A •  •   ← Many close neighbors
  •  •  •

Point B (Anomaly):
        •
        •
    B        ← Few distant neighbors
        •
        •
```

#### Step 2: Calculate Local Density
```
Local Density = 1 / Average distance to neighbors

Point A: Avg distance = 0.1 → Density = 10 (high)
Point B: Avg distance = 5.0 → Density = 0.2 (low)
```

#### Step 3: Compare to Neighbors' Density
```
LOF Score = Point's density / Neighbors' avg density

Point A: 10 / 10 = 1.0 (similar to neighbors) → NORMAL ✅
Point B: 0.2 / 10 = 0.02 (much lower) → ANOMALY 🚨
```

### 🎓 Example:

**Training Data** (Normal logins):
```
Cluster of normal logins:
Hour: 9-17, Location: NY, Device: laptop

Point A (Hour: 10, NY, laptop):
- 20 neighbors within distance 0.1
- Local density: 10
- Neighbors' avg density: 10
- LOF: 1.0 → NORMAL ✅

Point B (Hour: 3, Moscow, unknown):
- 20 neighbors within distance 5.0
- Local density: 0.2
- Neighbors' avg density: 10
- LOF: 0.02 → ANOMALY 🚨
```

### ⚙️ Parameters:
```python
LocalOutlierFactor(
    n_neighbors=20,      # Use 20 nearest neighbors
    contamination=0.1,   # Expect 10% anomalies
    novelty=True        # Can predict on new data
)
```

### ✅ Strengths:
- Detects local anomalies (not just global)
- No assumptions about data distribution
- Considers neighborhood context
- Good for clustered data

### ❌ Weaknesses:
- Sensitive to k parameter
- Computationally expensive
- Struggles with varying densities
- Memory intensive

---

## 4️⃣ Gaussian Mixture Model (GMM) 📊

### 🤔 What It Does:
Models data as a **mixture of Gaussian distributions**. Low probability = anomaly.

### 🎯 Core Idea:
**"Normal data follows patterns (distributions). Anomalies don't fit any pattern."**

Think of it like bell curves:
- **Normal data** = Fits under one of the bell curves
- **Anomaly data** = Doesn't fit under any bell curve

### 📊 How It Works:

#### Step 1: Fit Multiple Gaussian Distributions
```
Data Distribution:

    Cluster 1          Cluster 2
    (Morning)          (Afternoon)
      /\                  /\
     /  \                /  \
    /    \              /    \
   /      \            /      \
  /________\__________/________\
  6  8  10  12  14  16  18  20
           Hour of Day
```

#### Step 2: Calculate Probability
```
For each point, calculate:
P(point | Cluster 1) + P(point | Cluster 2)

High probability → Fits a pattern → NORMAL ✅
Low probability → Doesn't fit → ANOMALY 🚨
```

#### Step 3: Set Threshold
```
Log-likelihood threshold = 10th percentile

Point A: Log-likelihood = -5 (above threshold) → NORMAL ✅
Point B: Log-likelihood = -50 (below threshold) → ANOMALY 🚨
```

### 🎓 Example:

**Training Data** (Normal logins):
```
Cluster 1 (Morning): Hours 8-12
Cluster 2 (Afternoon): Hours 13-17

GMM learns two Gaussian distributions:
- μ1 = 10, σ1 = 2 (morning cluster)
- μ2 = 15, σ2 = 2 (afternoon cluster)
```

**Test Case 1** (Normal):
```
Hour: 10
P(10 | Cluster 1) = 0.4 (high)
P(10 | Cluster 2) = 0.1 (low)
Total probability = 0.5 (high)
Log-likelihood = -0.7
→ Prediction: NORMAL ✅
```

**Test Case 2** (Anomaly):
```
Hour: 3
P(3 | Cluster 1) = 0.001 (very low)
P(3 | Cluster 2) = 0.0001 (very low)
Total probability = 0.0011 (very low)
Log-likelihood = -6.8
→ Prediction: ANOMALY 🚨
```

### ⚙️ Parameters:
```python
GaussianMixture(
    n_components=2,           # Fit 2 Gaussian distributions
    covariance_type='full',   # Full covariance matrix
    random_state=42          # Reproducible results
)
```

### ✅ Strengths:
- Probabilistic interpretation
- Can model complex distributions
- Soft clustering (probabilities)
- Good for multi-modal data

### ❌ Weaknesses:
- Assumes Gaussian distributions
- Sensitive to initialization
- Requires choosing number of components
- Can be slow to converge

---

## 🎯 Ensemble Voting - How They Work Together

### 🤔 Why Use Multiple Algorithms?

**Each algorithm has different strengths:**
- **Isolation Forest**: Fast, good for global outliers
- **One-Class SVM**: Good boundaries, robust
- **LOF**: Good for local outliers, density-based
- **GMM**: Probabilistic, good for clusters

**By combining them, we get the best of all worlds!**

### 📊 How Ensemble Works:

#### Step 1: Each Algorithm Votes
```
Activity: john.doe login at 3 AM from Moscow

Isolation Forest:  ANOMALY (score: 0.8)
One-Class SVM:     ANOMALY (score: 0.6)
LOF:               ANOMALY (score: 0.7)
GMM:               ANOMALY (score: 0.9)

Votes: 4 ANOMALY, 0 NORMAL
```

#### Step 2: Majority Vote
```
If ≥ 2 algorithms say ANOMALY:
    → Final prediction: ANOMALY 🚨
Else:
    → Final prediction: NORMAL ✅
```

#### Step 3: Calculate Confidence
```
Confidence = (Number of ANOMALY votes) / (Total algorithms)

4 out of 4 vote ANOMALY:
Confidence = 4/4 = 100% → Very confident! ✅
```

### 🎓 Example Scenarios:

#### Scenario 1: Clear Anomaly
```
Activity: Login from Moscow at 3 AM with bot

Isolation Forest:  ANOMALY ✅
One-Class SVM:     ANOMALY ✅
LOF:               ANOMALY ✅
GMM:               ANOMALY ✅

Ensemble: ANOMALY (4/4 = 100% confidence) 🚨
```

#### Scenario 2: Clear Normal
```
Activity: Login from NY at 10 AM with laptop

Isolation Forest:  NORMAL ✅
One-Class SVM:     NORMAL ✅
LOF:               NORMAL ✅
GMM:               NORMAL ✅

Ensemble: NORMAL (0/4 = 0% anomaly) ✅
```

#### Scenario 3: Borderline Case
```
Activity: Login at 9 PM (late but not unusual)

Isolation Forest:  NORMAL ✅
One-Class SVM:     ANOMALY ❌
LOF:               NORMAL ✅
GMM:               NORMAL ✅

Ensemble: NORMAL (1/4 = 25% anomaly) ✅
→ Not enough votes for anomaly
```

#### Scenario 4: Disagreement
```
Activity: Weekend login (unusual but legitimate)

Isolation Forest:  ANOMALY ❌
One-Class SVM:     ANOMALY ❌
LOF:               NORMAL ✅
GMM:               NORMAL ✅

Ensemble: TIE (2/4 = 50%)
→ Use threshold: ≥50% = ANOMALY ⚠️
→ But low confidence (50%)
```

---

## 📊 Algorithm Comparison

| Algorithm | Speed | Accuracy | Memory | Best For |
|-----------|-------|----------|--------|----------|
| **Isolation Forest** | ⚡⚡⚡ Fast | ⭐⭐⭐ Good | 💾 Low | Global outliers |
| **One-Class SVM** | ⚡ Slow | ⭐⭐⭐⭐ Excellent | 💾💾💾 High | Complex boundaries |
| **LOF** | ⚡⚡ Medium | ⭐⭐⭐⭐ Excellent | 💾💾 Medium | Local outliers |
| **GMM** | ⚡⚡ Medium | ⭐⭐⭐ Good | 💾💾 Medium | Clustered data |
| **Ensemble** | ⚡⚡ Medium | ⭐⭐⭐⭐⭐ Best | 💾💾💾 High | Production use |

---

## 🎯 Complete Flow Diagram

```
┌─────────────────────────────────────────────────────────┐
│              NEW ACTIVITY TO ANALYZE                    │
│  User: john.doe, Hour: 3, Location: Moscow             │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│           FEATURE EXTRACTION (50+ features)             │
│  ├─ Temporal: hour=3, day=Friday, weekend=0            │
│  ├─ Geographic: location=Moscow, risk=0.9              │
│  ├─ Device: device=unknown, new_device=1               │
│  └─ Behavioral: session=600, resource=admin            │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│              ALGORITHM 1: ISOLATION FOREST              │
│  ├─ Build 100 random trees                             │
│  ├─ Calculate path length: 2 splits (short!)           │
│  ├─ Score: 0.8 (high anomaly)                          │
│  └─ Prediction: ANOMALY 🚨                             │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│              ALGORITHM 2: ONE-CLASS SVM                 │
│  ├─ Map to high-dimensional space                      │
│  ├─ Calculate distance to boundary: 0.6 (outside)      │
│  ├─ Score: 0.6 (anomaly)                               │
│  └─ Prediction: ANOMALY 🚨                             │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│         ALGORITHM 3: LOCAL OUTLIER FACTOR               │
│  ├─ Find 20 nearest neighbors                          │
│  ├─ Calculate local density: 0.2 (low)                 │
│  ├─ Compare to neighbors: LOF = 0.02 (very low)        │
│  └─ Prediction: ANOMALY 🚨                             │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│          ALGORITHM 4: GAUSSIAN MIXTURE MODEL            │
│  ├─ Calculate probability: P = 0.001 (very low)        │
│  ├─ Log-likelihood: -6.8 (below threshold)             │
│  ├─ Score: 0.9 (high anomaly)                          │
│  └─ Prediction: ANOMALY 🚨                             │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                  ENSEMBLE VOTING                        │
│  ├─ Isolation Forest: ANOMALY ✅                       │
│  ├─ One-Class SVM: ANOMALY ✅                          │
│  ├─ LOF: ANOMALY ✅                                    │
│  ├─ GMM: ANOMALY ✅                                    │
│  ├─ Vote: 4/4 = 100% ANOMALY                          │
│  └─ Final Prediction: ANOMALY 🚨                       │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│            INTELLIGENCE LAYER ANALYSIS                  │
│  ├─ Attack Type: Account Takeover                      │
│  ├─ Risk Score: 92/100 (CRITICAL)                      │
│  ├─ Confidence: 95%                                    │
│  └─ Action: Immediate account lockdown                 │
└─────────────────────────────────────────────────────────┘
```

---

## 💡 Key Takeaways

### For Each Algorithm:

1. **Isolation Forest** 🌲
   - Isolates anomalies using random trees
   - Fast and efficient
   - Good for global outliers

2. **One-Class SVM** 🎯
   - Draws boundary around normal data
   - Robust and accurate
   - Good for complex patterns

3. **Local Outlier Factor** 📍
   - Compares density to neighbors
   - Detects local anomalies
   - Good for clustered data

4. **Gaussian Mixture** 📊
   - Models probability distributions
   - Probabilistic interpretation
   - Good for multi-modal data

### For Ensemble:

- **Combines all 4 algorithms**
- **Majority voting** (≥2 votes = anomaly)
- **Higher accuracy** than any single algorithm
- **More robust** to edge cases
- **Production-ready** performance

---

**Generated**: February 6, 2026
**Algorithms**: 4 (Isolation Forest, SVM, LOF, GMM)
**Ensemble Method**: Majority Voting
**Status**: ✅ Production Ready
