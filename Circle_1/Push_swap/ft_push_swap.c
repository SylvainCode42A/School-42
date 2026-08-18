/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_push_swap.c                                     :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 12:07:41 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/24 22:50:55 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

void	count_disorder_list(t_ctrl *ctrl)
{
	t_list	*current;
	size_t	comparisons;
	float	disorder;

	comparisons = 0;
	disorder = 0.0f;
	if (!ctrl || !ctrl->first || !ctrl->first->next)
	{
		ctrl->count_disorder = 0.0f;
		return ;
	}
	current = ctrl->first;
	while (current->next)
	{
		if (current->data > current->next->data)
			disorder += 1.0f;
		current = current->next;
		comparisons++;
	}
	ctrl->count_disorder = disorder / (float)comparisons;
	return ;
}

void	adaptive_mode(t_ctrl *ctrl, t_list **b)
{
	if (ctrl->len_list <= 5 || ctrl->count_disorder < 0.2f)
	{
		simple_mode(ctrl, b);
		ctrl->strat = "Adaptive / O(n2)";
	}
	else if (ctrl->count_disorder >= 0.2f && ctrl->count_disorder < 0.5f)
	{
		medium_mode(ctrl, b);
		ctrl->strat = "Adaptive / O(n√n))";
	}
	else
	{
		complex_mode(ctrl, b);
		ctrl->strat = "Adaptive / O(n log n)";
	}
}

void	get_strategie(t_ctrl *ctrl, t_list **b)
{
	if (ft_strcmp("adaptive", ctrl->strat) == 0)
		adaptive_mode(ctrl, b);
	else if (ft_strcmp("Simple / O(n2)", ctrl->strat) == 0)
		simple_mode(ctrl, b);
	else if (ft_strcmp("Medium / O(n√n)", ctrl->strat) == 0)
		medium_mode(ctrl, b);
	else if (ft_strcmp("Complex / O(n log n)", ctrl->strat) == 0)
		complex_mode(ctrl, b);
}

int	free_if_disorder_null(t_ctrl *ctrl)
{
	if (ctrl->count_disorder == 0.0f)
	{
		free_list(&ctrl->first, NULL);
		return (0);
	}
	return (1);
}

t_list	*ft_push_swap(int argc, char **argv, t_ctrl *ctrl)
{
	t_list	*a;
	t_list	*b;

	b = NULL;
	a = NULL;
	if (!ctrl)
		return (NULL);
    take_strat(argc, argv, ctrl);
    a = ctrl->first;
    if (!a)
    {
        write(2, "Error\n", 7);
        return (NULL);
    }
	count_disorder_list(ctrl);
	if (!free_if_disorder_null(ctrl))
		return (NULL);
	get_strategie(ctrl, &b);
	if (ctrl->bench)
		print_bench(ctrl);
	return (a);
}
