class AppState:
    def __init__(self):

       
        # Founder Profile
      
        self.name = None
        self.industry = None
        self.sub_domain = None

        self.venture_model = None
        self.customer_type = None

        self.market_scope = None   # fixed

        self.budget = None
        self.hours = None
        self.experience = None

       
        # Opportunity Engine
       
        self.generated_opportunities = None
        self.selected_opportunity = None
        self.selected_opportunity_full = None

        # Differentiation Engine
       
        self.differentiation_report = None

       
        # Simulation Engine
       
        self.financial_mode = None
        self.price = 0
        self.cost = 0
        self.fixed_cost = 0
        self.customers = 0
        self.growth_rate = 0.05
        self.simulation_results = None
        self.break_even_month = None

       
        # Evaluation 
       
        self.evaluation_report = None
        self.viability_score = None

        
        # Decision Layer
     
        self.decision_verdict = None
        self.initial_customers = 20
        
        # Simulation Financial Defaults
      
        self.initial_customers = 20
        self.growth_rate = 0.15
        self.churn_rate = 0.05
        self.price = 1000
        self.fixed_cost = 20000
        self.variable_cost = 300
        self.simulation_results = []
        self.evaluation_scores = {}
        self.selected_opportunity_full = None
        self.simulation_results = []
    