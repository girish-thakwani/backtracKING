def theSkynet():
    def backtrack(params):
        if base_case_condition:
            results.append(copy_of_solution)
            return

        for choice in choices:
            if violates_constraints:
                continue

            make_choice
            backtrack(updated_params)
            undo_choice

    backtrack(initial_params)        
    #print("Skynet is online.")

if __name__ == "__main__":
    theSkynet()
