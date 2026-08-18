/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_push_swap_ext1.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 11:59:45 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/24 23:23:42 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_push_swap.h"

void	init_ctrl(t_ctrl **ctrl)
{
	*ctrl = malloc(sizeof(t_ctrl));
	if (!*ctrl)
		return ;
	(*ctrl)->strat = "adaptive";
	(*ctrl)->bench = 0;
	(*ctrl)->count_ra = 0;
	(*ctrl)->count_rb = 0;
	(*ctrl)->count_rr = 0;
	(*ctrl)->count_pb = 0;
	(*ctrl)->count_pa = 0;
	(*ctrl)->count_sa = 0;
	(*ctrl)->count_sb = 0;
	(*ctrl)->count_ss = 0;
	(*ctrl)->count_rra = 0;
	(*ctrl)->count_rrb = 0;
	(*ctrl)->count_rrr = 0;
	(*ctrl)->count_disorder = 0.0f;
	(*ctrl)->len_list = 0;
	(*ctrl)->first = NULL;
	(*ctrl)->last = NULL;
}

int if_strat(t_ctrl *ctrl, char **argv, int i)
{
    if (!ft_strcmp(argv[i], "--simple"))
        ctrl->strat = "Simple / O(n2)";
    else if (!ft_strcmp(argv[i], "--medium"))
        ctrl->strat = "Medium / O(n√n)";
    else if (!ft_strcmp(argv[i], "--complex"))
        ctrl->strat = "Complex / O(n log n)";
    else if (!ft_strcmp(argv[i], "--bench"))
        ctrl->bench = 1;
    else if (!ft_strcmp(argv[i], "--adaptive"))
        ctrl->strat = "adaptive";
    else
        return (0);
    return (1);
}

void free_all(t_ctrl *ctrl)
{
    free_list(&ctrl->first, NULL);
	free(ctrl);
}

void	take_strat(int argc, char **argv, t_ctrl *ctrl)
{
	int     i;
    char    **parts;
    int     j;

	i = 1;
	while (i < argc)
	{
        if (!if_strat(ctrl, argv, i))
        {
            j = 0;
            parts = ft_split(argv[i], ' ');
            while (parts[j])
            {
                ok_for_list(parts[j], ctrl);
                free(parts[j++]);
            }
            free(parts);
        }
        i++;
	}
	if (ctrl->len_list < 2 || !verify_double(ctrl))
	{
        free_all(ctrl);
		exit(1);
	}
}

void	ok_for_list(char *arg, t_ctrl *ctrl)
{
	int	value;

	if (!verify_sign(arg) || !parse_int_strict(arg, &value))
	{
		write(2, "Error\n", 6);
		free_list(&ctrl->first, NULL);
		free(ctrl);
		exit(1);
	}
	ft_lstback(value, ctrl);
	ctrl->len_list++;
}

int	verify_sign(const char *s)
{
	size_t	i;

	i = 0;
	if (!s || s[0] == '\0')
		return (0);
	if (s[i] == '+' || s[i] == '-')
		i++;
	if (s[i] == '\0')
		return (0);
	while (s[i])
	{
		if (s[i] < '0' || s[i] > '9')
			return (0);
		i++;
	}
	return (1);
}
