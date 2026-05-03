

from optimization.optimization_problem import Optimization_Problem
import random


class Optimization_Algorithms():
    """
        Optimization class with different optimization method implementations
    """

    @classmethod
    def exhaustive_search(cls):
        """
            calculate the best values for toast and wait duration by searching all values exhaustively.
        """
        best_utility = float('-inf')
        best_solution = None

        for toast_duration in range(1,101):
            for wait_duration in range(1,101):
                utility = Optimization_Problem.utility(
                                toast_duration = toast_duration,
                                wait_duration = wait_duration)
                
                if utility > best_utility:
                    best_utility = utility
                    best_solution = (toast_duration,wait_duration)
        return best_solution, best_utility
    


    @classmethod
    def hill_climbing(cls):
        """
            calculate the best values for toast and wait duration by implementing Hill Climbing
        """
    
        toast_duration = random.randint(1, 100)
        wait_duration = random.randint(1, 100)
        best_utility = Optimization_Problem.utility(
            toast_duration = toast_duration,
            wait_duration = wait_duration
        )
        best_solution = (toast_duration, wait_duration)

        while True:
            better_neighbor_toast = toast_duration
            better_neighbor_wait = wait_duration
            found_better = False
            better_utility = Optimization_Problem.utility(
                toast_duration = toast_duration,
                wait_duration = wait_duration
            )

            for neighbor_toast in range(toast_duration - 1, toast_duration + 2):
                for neighbor_wait in range(wait_duration - 1, wait_duration + 2):

                    if not (1 <= neighbor_toast <= 100 and 1 <= neighbor_wait <= 100):
                        continue

                    if neighbor_toast == toast_duration and neighbor_wait == wait_duration:
                        continue

                    neighbor_utility = Optimization_Problem.utility(
                        toast_duration = neighbor_toast,
                        wait_duration = neighbor_wait
                    )

                    if neighbor_utility > best_utility:
                        better_utility = neighbor_utility
                        better_neighbor_toast = neighbor_toast
                        better_neighbor_wait = neighbor_wait
                        found_better = True

            if not found_better:
                return best_solution, best_utility

            toast_duration = better_neighbor_toast
            wait_duration = better_neighbor_wait
            best_utility = better_utility
            best_solution = (better_neighbor_toast, better_neighbor_wait)



    @classmethod
    def gradient_ascent(cls):
        """
            Calculate the best values for toast_duration, wait_duration and power.
            This will require a mixture of hill climbing and Gradient Ascent
        """
        

        hill_climbing_bestsolution_tuple = cls.hill_climbing()[0]
        toast_duration = hill_climbing_bestsolution_tuple [0]
        wait_duration = hill_climbing_bestsolution_tuple [1]
        power = random.uniform (0, 2)
        learning_rate = 0.0001


        while True:

            power_gradient = (Optimization_Problem.utility(
                    toast_duration = toast_duration,
                    wait_duration = wait_duration,
                    power = power + 0.0001
                ) - Optimization_Problem.utility(
                    toast_duration = toast_duration,
                    wait_duration = wait_duration,
                    power = power
                )) / 0.0001
            
            utility_before = Optimization_Problem.utility(
                 toast_duration = toast_duration,
                 wait_duration = wait_duration,
                 power = power
            )

            power_jump = power + power_gradient * learning_rate

            if power_jump < 0.0:
                power_jump = 0.0
            elif power_jump > 2.0:
                power_jump = 2.0

            utility_after = Optimization_Problem.utility(
                 toast_duration = toast_duration,
                 wait_duration = wait_duration,
                 power = power_jump
            )
            
            if (utility_after - utility_before) < 0000.1:
                 return (toast_duration, wait_duration, power), utility_after
            
            power = power_jump

