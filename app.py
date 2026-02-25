<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Generative AI Agricultural Query Resolution System</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }

        header {
            background: linear-gradient(135deg, #2d5a27 0%, #4a7c59 100%);
            color: white;
            padding: 2rem 0;
            text-align: center;
            box-shadow: 0 4px 20px rgba(45, 90, 39, 0.3);
        }

        h1 {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }

        .subtitle {
            font-size: 1.2rem;
            opacity: 0.95;
            font-weight: 300;
        }

        .section {
            background: white;
            margin: 3rem 0;
            padding: 3rem;
            border-radius: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }

        .section:hover {
            transform: translateY(-5px);
            box-shadow: 0 20px 60px rgba(0,0,0,0.15);
        }

        .section h2 {
            font-size: 2rem;
            color: #2d5a27;
            margin-bottom: 1.5rem;
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .highlight {
            background: linear-gradient(135deg, #4a7c59, #6b9b73);
            color: white;
            padding: 2rem;
            border-radius: 15px;
            margin: 2rem 0;
            text-align: center;
        }

        .highlight h3 {
            font-size: 1.5rem;
            margin-bottom: 1rem;
        }

        .features-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            margin-top: 2rem;
        }

        .feature-card {
            background: #f8f9fa;
            padding: 2rem;
            border-radius: 15px;
            border-left: 5px solid #4a7c59;
            transition: all 0.3s ease;
        }

        .feature-card:hover {
            background: white;
            box-shadow: 0 10px 30px rgba(74, 124, 89, 0.2);
            transform: translateX(10px);
        }

        .feature-icon {
            font-size: 2.5rem;
            color: #4a7c59;
            margin-bottom: 1rem;
        }

        .architecture-diagram {
            text-align: center;
            margin: 2rem 0;
        }

        .architecture-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1.5rem 2rem;
            border-radius: 10px;
            margin: 1rem auto;
            max-width: 600px;
            font-weight: 500;
        }

        footer {
            background: #2d5a27;
            color: white;
            text-align: center;
            padding: 2rem 0;
            margin-top: 3rem;
        }

        @media (max-width: 768px) {
            h1 { font-size: 2rem; }
            .section { margin: 2rem 0; padding: 2rem 1.5rem; }
            .features-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <header>
        <div class="container">
            <h1><i class="fas fa-seedling"></i> AgriAI Query Resolution System</h1>
            <p class="subtitle">Generative AI Powered Agricultural Intelligence</p>
        </div>
    </header>

    <div class="container">
        <section class="section">
            <h2><i class="fas fa-info-circle"></i> General Description</h2>
            <p>A <strong>Generative AI Powered Agricultural Query Resolution System</strong> is designed to act as an intelligent assistant for farmers, agribusinesses, and policymakers. Its core purpose is to <strong>transform raw agricultural data into clear, actionable insights</strong> through a conversational interface.</p>
        </section>

        <section class="section">
            <h2><i class="fas fa-star"></i> Novelty / Uniqueness</h2>
            <div class="highlight">
                <h3>🌱 Beyond Traditional Platforms</h3>
                <p>The system stands out because it goes <strong>beyond traditional advisory platforms and static knowledge bases</strong>. Its uniqueness lies in how it combines <strong>advanced AI capabilities with localized agricultural needs</strong> to create a dynamic, farmer-centric solution.</p>
            </div>
        </section>

        <section class="section">
            <h2><i class="fas fa-chart-line"></i> Business / Social Impact</h2>
            <div class="features-grid">
                <div class="feature-card">
                    <div class="feature-icon"><i class="fas fa-bolt"></i></div>
                    <h3>Improved Efficiency</h3>
                    <p>Farmers make better decisions, reducing input costs (fertilizer, water, pesticides).</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon"><i class="fas fa-shopping-cart"></i></div>
                    <h3>Market Advantage</h3>
                    <p>Agribusinesses gain real-time insights into demand, supply, and pricing trends.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon"><i class="fas fa-arrow-up"></i></div>
                    <h3>Revenue Growth</h3>
                    <p>AI-driven recommendations increase crop yields, boosting farmer income.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon"><i class="fas fa-globe"></i></div>
                    <h3>Scalability</h3>
                    <p>Serves millions of farmers simultaneously, cost-effective at scale.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon"><i class="fas fa-balance-scale"></i></div>
                    <h3>Policy Alignment</h3>
                    <p>Supports digital agriculture, sustainability, and smart farming programs.</p>
                </div>
            </div>
        </section>

        <section class="section">
            <h2><i class="fas fa-cogs"></i> Technology Architecture</h2>
            <div class="architecture-diagram">
                <div class="architecture-box">
                    <strong>Robust, Scalable, Modular Architecture</strong><br>
                    Handles diverse data sources, real-time queries, and multilingual support
                </div>
            </div>
        </section>

        <section class="section">
            <h2><i class="fas fa-tasks"></i> Scope of Work</h2>
            <p>The scope defines the <strong>modules, functionalities, and implementation boundaries</strong> of the project. It ensures clarity on what will be delivered, how it will be structured, and the expected outcomes.</p>
            <div class="highlight">
                <h3>Key Deliverables</h3>
                <ul style="text-align: left; max-width: 600px; margin: 0 auto;">
                    <li>Complete system modules</li>
                    <li>Defined functionalities</li>
                    <li>Clear implementation boundaries</li>
                    <li>Expected outcomes documentation</li>
                </ul>
            </div>
        </section>
    </div>

    <footer>
        <div class="container">
            <p><i class="fas fa-leaf"></i> Empowering Agriculture Through AI Innovation</p>
            <p>&copy; 2026 AgriAI Solutions. All rights reserved.</p>
        </div>
    </footer>
</body>
</html>
