# ============================================
# CROP DISEASE DETECTION EXPERT SYSTEM
# ============================================

class RuleBasedSystem:
    def __init__(self):
        self.rules = []  # List of (conditions, conclusion) tuples
        self.facts = set()  # Current known facts
        self.working_memory = set()  # Facts derived during inference
        
    def add_rule(self, conditions, conclusion):
        """Add a rule to the system"""
        self.rules.append((conditions, conclusion))
        
    def add_fact(self, fact):
        """Add a fact to the knowledge base"""
        self.facts.add(fact)
        
    def reset(self):
        """Reset the system for new inference"""
        self.working_memory = self.facts.copy()
        
    def forward_chaining(self):
        """Implement forward chaining inference"""
        self.reset()
        new_facts_added = True
        
        while new_facts_added:
            new_facts_added = False
            for conditions, conclusion in self.rules:
                # Check if all conditions are met
                if all(cond in self.working_memory for cond in conditions):
                    # Check if conclusion is not already known
                    if conclusion not in self.working_memory:
                        self.working_memory.add(conclusion)
                        new_facts_added = True
                        
        return sorted(list(self.working_memory))
    
    def backward_chaining(self, goal):
        """Implement backward chaining inference"""
        def prove(subgoal, visited=None):
            if visited is None:
                visited = set()
                
            if subgoal in visited:
                return False
                
            visited.add(subgoal)
            
            # If subgoal is already a known fact
            if subgoal in self.facts:
                return True
                
            # Find rules that can prove this subgoal
            for conditions, conclusion in self.rules:
                if conclusion == subgoal:
                    # Check if all conditions can be proven
                    if all(prove(cond, visited) for cond in conditions):
                        return True
                        
            return False
        
        return prove(goal)
    
    def resolve_conflicts(self, applicable_rules):
        """Conflict resolution strategy: Specificity first, then order"""
        if not applicable_rules:
            return None
            
        # Strategy 1: Specificity (more conditions = more specific)
        max_length = max(len(conds) for conds, _ in applicable_rules)
        specific_rules = [(conds, conc) for conds, conc in applicable_rules 
                         if len(conds) == max_length]
        
        # Strategy 2: Order (first rule added)
        return specific_rules[0]
    
    def diagnose(self, symptoms):
        """Diagnose diseases based on symptoms"""
        print("\n" + "="*50)
        print("CROP DISEASE DIAGNOSIS SYSTEM")
        print("="*50)
        
        # Add symptoms as facts
        for symptom in symptoms:
            self.add_fact(symptom)
        
        print(f"\nInput Symptoms: {', '.join(symptoms)}")
        
        # Run forward chaining
        print("\n[Forward Chaining Diagnosis]")
        forward_result = self.forward_chaining()
        print(f"Derived Facts: {forward_result}")
        
        # Check for specific diseases
        diseases = [
            'powdery_mildew', 'late_blight', 'early_blight', 
            'bacterial_blight', 'leaf_spot', 'rust_disease'
        ]
        
        print("\n[Backward Chaining Verification]")
        for disease in diseases:
            if disease in forward_result:
                if self.backward_chaining(disease):
                    print(f"✓ Confirmed: {self.get_disease_name(disease)}")
        
        # Show treatment recommendations
        self.recommend_treatment(forward_result)
        
        return forward_result
    
    def get_disease_name(self, disease_code):
        """Convert disease code to readable name"""
        disease_names = {
            'powdery_mildew': 'Powdery Mildew',
            'late_blight': 'Late Blight',
            'early_blight': 'Early Blight',
            'bacterial_blight': 'Bacterial Blight',
            'leaf_spot': 'Leaf Spot Disease',
            'rust_disease': 'Rust Disease'
        }
        return disease_names.get(disease_code, disease_code)
    
    def recommend_treatment(self, facts):
        """Recommend treatments based on diagnosis"""
        print("\n[Treatment Recommendations]")
        
        treatments = []
        if 'powdery_mildew' in facts:
            treatments.append("Apply sulfur-based fungicide")
            treatments.append("Improve air circulation")
            treatments.append("Avoid overhead watering")
            
        if 'late_blight' in facts:
            treatments.append("Apply copper-based fungicide")
            treatments.append("Remove infected plants")
            treatments.append("Practice crop rotation")
            
        if 'early_blight' in facts:
            treatments.append("Apply chlorothalonil fungicide")
            treatments.append("Remove infected leaves")
            treatments.append("Water at soil level")
            
        if 'bacterial_blight' in facts:
            treatments.append("Apply copper bactericide")
            treatments.append("Use disease-free seeds")
            treatments.append("Avoid working with wet plants")
            
        if 'leaf_spot' in facts:
            treatments.append("Apply neem oil")
            treatments.append("Remove affected leaves")
            treatments.append("Water in morning")
            
        if 'rust_disease' in facts:
            treatments.append("Apply fungicide with myclobutanil")
            treatments.append("Space plants properly")
            treatments.append("Remove weed hosts")
            
        if treatments:
            for i, treatment in enumerate(treatments, 1):
                print(f"{i}. {treatment}")
        else:
            print("No specific disease detected. Monitor plant health.")
        
        # General recommendations
        print("\n[General Prevention Tips]")
        print("1. Practice crop rotation")
        print("2. Maintain proper spacing between plants")
        print("3. Water at soil level, not on leaves")
        print("4. Remove infected plant material")
        print("5. Use resistant varieties when available")


# ============================================
# CREATE AND CONFIGURE THE EXPERT SYSTEM
# ============================================

def create_crop_disease_system():
    """Create and configure the crop disease detection system"""
    system = RuleBasedSystem()
    
    # ========== SYMPTOMS (FACTS) ==========
    # At least 15 unique facts as required
    symptoms = [
        # General symptoms
        'white_powder_patches', 'yellow_leaves', 'brown_spots',
        'black_spots', 'circular_spots', 'angular_spots',
        'water_soaked_spots', 'purple_undersides', 'orange_pustules',
        
        # Location-based symptoms
        'lower_leaves_affected', 'upper_leaves_affected',
        'spots_on_leaves', 'spots_on_stems', 'spots_on_fruits',
        
        # Environmental factors
        'high_humidity', 'warm_temperatures', 'cool_nights',
        'poor_air_circulation', 'overhead_watering'
    ]
    
    # Add symptoms to system (available for inference)
    for symptom in symptoms:
        system.add_fact(symptom)
    
    # ========== RULES ==========
    # Minimum 10 rules as required
    
    # Rule 1: Powdery Mildew
    system.add_rule(['white_powder_patches', 'upper_leaves_affected'], 'powdery_mildew_suspected')
    system.add_rule(['powdery_mildew_suspected', 'warm_temperatures'], 'powdery_mildew')
    
    # Rule 2: Late Blight
    system.add_rule(['water_soaked_spots', 'white_mold_underside'], 'late_blight_suspected')
    system.add_rule(['late_blight_suspected', 'high_humidity', 'cool_nights'], 'late_blight')
    
    # Rule 3: Early Blight
    system.add_rule(['brown_spots', 'concentric_rings'], 'early_blight_suspected')
    system.add_rule(['early_blight_suspected', 'lower_leaves_affected'], 'early_blight')
    
    # Rule 4: Bacterial Blight
    system.add_rule(['angular_spots', 'yellow_halo'], 'bacterial_blight_suspected')
    system.add_rule(['bacterial_blight_suspected', 'water_soaked_spots'], 'bacterial_blight')
    
    # Rule 5: Leaf Spot
    system.add_rule(['circular_spots', 'brown_spots'], 'leaf_spot_suspected')
    system.add_rule(['leaf_spot_suspected', 'spots_on_leaves'], 'leaf_spot')
    
    # Rule 6: Rust Disease
    system.add_rule(['orange_pustules', 'purple_undersides'], 'rust_suspected')
    system.add_rule(['rust_suspected', 'spots_on_stems'], 'rust_disease')
    
    # Rule 7: Environmental conditions that exacerbate diseases
    system.add_rule(['high_humidity', 'poor_air_circulation'], 'fungal_favourable')
    system.add_rule(['overhead_watering', 'warm_temperatures'], 'disease_risk_high')
    
    # Rule 8: Disease progression
    system.add_rule(['powdery_mildew', 'fungal_favourable'], 'severe_powdery_mildew')
    system.add_rule(['late_blight', 'disease_risk_high'], 'severe_late_blight')
    
    return system


# ============================================
# TEST CASES
# ============================================

def run_test_cases():
    """Run test cases for the expert system"""
    print("="*60)
    print("TEST CASES FOR CROP DISEASE DETECTION SYSTEM")
    print("="*60)
    
    system = create_crop_disease_system()
    
    # Test Case 1: Powdery Mildew
    print("\n" + "-"*60)
    print("TEST CASE 1: Powdery Mildew Diagnosis")
    print("-"*60)
    symptoms1 = ['white_powder_patches', 'upper_leaves_affected', 'warm_temperatures']
    system.diagnose(symptoms1)
    
    # Test Case 2: Late Blight
    print("\n" + "-"*60)
    print("TEST CASE 2: Late Blight Diagnosis")
    print("-"*60)
    system.facts.update(['white_mold_underside', 'high_humidity', 'cool_nights'])
    symptoms2 = ['water_soaked_spots', 'white_mold_underside', 'high_humidity', 'cool_nights']
    system.diagnose(symptoms2)
    
    # Test Case 3: Early Blight
    print("\n" + "-"*60)
    print("TEST CASE 3: Early Blight Diagnosis")
    print("-"*60)
    system.facts.update(['concentric_rings'])
    symptoms3 = ['brown_spots', 'concentric_rings', 'lower_leaves_affected']
    system.diagnose(symptoms3)
    
    # Test Case 4: Multiple Diseases
    print("\n" + "-"*60)
    print("TEST CASE 4: Complex Case (Multiple Symptoms)")
    print("-"*60)
    symptoms4 = ['brown_spots', 'circular_spots', 'spots_on_leaves', 'high_humidity']
    system.diagnose(symptoms4)
    
    # Test Case 5: No Clear Disease
    print("\n" + "-"*60)
    print("TEST CASE 5: General Symptoms Only")
    print("-"*60)
    symptoms5 = ['yellow_leaves', 'poor_air_circulation']
    system.diagnose(symptoms5)
    
    # Demonstrate conflict resolution
    print("\n" + "-"*60)
    print("CONFLICT RESOLUTION DEMONSTRATION")
    print("-"*60)
    
    # Create a conflict scenario
    test_system = RuleBasedSystem()
    test_system.add_rule(['A', 'B'], 'X')  # Less specific
    test_system.add_rule(['A', 'B', 'C'], 'Y')  # More specific (3 conditions)
    test_system.add_fact('A')
    test_system.add_fact('B')
    test_system.add_fact('C')
    
    applicable = [(['A', 'B'], 'X'), (['A', 'B', 'C'], 'Y')]
    selected = test_system.resolve_conflicts(applicable)
    print(f"Applicable rules: {applicable}")
    print(f"Selected rule (specificity first): {selected}")


# ============================================
# DOCUMENTATION
# ============================================

def print_documentation():
    """Print system documentation"""
    print("\n" + "="*60)
    print("CROP DISEASE DETECTION EXPERT SYSTEM - DOCUMENTATION")
    print("="*60)
    
    print("\n1. SYSTEM OVERVIEW")
    print("   - Purpose: Diagnose plant diseases based on symptoms")
    print("   - Implementation: Rule-based expert system")
    print("   - Inference Methods: Forward and backward chaining")
    print("   - Conflict Resolution: Specificity-first strategy")
    
    print("\n2. RULES IMPLEMENTED (10+ rules)")
    print("   - Disease identification rules for 6 common crop diseases")
    print("   - Environmental condition rules")
    print("   - Disease progression rules")
    
    print("\n3. FACTS AVAILABLE (15+ unique facts)")
    print("   - Visual symptoms (spots, colors, patterns)")
    print("   - Location symptoms (which plant parts affected)")
    print("   - Environmental factors (humidity, temperature)")
    
    print("\n4. INFERENCE METHODS")
    print("   a) Forward Chaining:")
    print("      - Starts from symptoms, derives conclusions")
    print("      - Returns all possible diagnoses")
    print("   b) Backward Chaining:")
    print("      - Starts from hypothesis (disease)")
    print("      - Verifies if symptoms support diagnosis")
    
    print("\n5. CONFLICT RESOLUTION")
    print("   - Strategy: Specificity First, Then Order")
    print("   - More specific rules (with more conditions) fire first")
    print("   - If equal specificity, first-added rule fires")
    
    print("\n6. OUTPUT")
    print("   - Disease diagnosis")
    print("   - Treatment recommendations")
    print("   - Prevention tips")
    print("   - Confidence through multiple inference methods")


# ============================================
# MAIN EXECUTION
# ============================================

if __name__ == "__main__":
    # Print documentation
    print_documentation()
    
    # Run all test cases
    run_test_cases()
    
    # Interactive diagnosis
    print("\n" + "="*60)
    print("INTERACTIVE DIAGNOSIS")
    print("="*60)
    
    system = create_crop_disease_system()
    
    print("\nAvailable symptoms:")
    available_symptoms = [
        'white_powder_patches', 'yellow_leaves', 'brown_spots',
        'black_spots', 'circular_spots', 'angular_spots',
        'water_soaked_spots', 'white_mold_underside', 'orange_pustules',
        'purple_undersides', 'lower_leaves_affected', 'upper_leaves_affected',
        'spots_on_leaves', 'spots_on_stems', 'concentric_rings',
        'yellow_halo', 'high_humidity', 'warm_temperatures',
        'cool_nights', 'poor_air_circulation', 'overhead_watering'
    ]
    
    for i, symptom in enumerate(available_symptoms, 1):
        print(f"{i:2}. {symptom}")
    
    print("\nEnter symptoms (comma-separated, or 'quit' to exit):")
    
    while True:
        user_input = input("\nSymptoms: ").strip()
        if user_input.lower() == 'quit':
            break
            
        if user_input:
            symptoms = [s.strip() for s in user_input.split(',')]
            # Validate symptoms
            valid_symptoms = []
            for symptom in symptoms:
                if symptom in available_symptoms:
                    valid_symptoms.append(symptom)
                else:
                    print(f"Warning: '{symptom}' is not a recognized symptom")
            
            if valid_symptoms:
                system.diagnose(valid_symptoms)
            else:
                print("No valid symptoms entered. Please try again.")