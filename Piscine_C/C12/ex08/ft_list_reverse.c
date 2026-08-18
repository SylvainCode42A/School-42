/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_reverse.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/14 01:26:46 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 13:29:53 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

void ft_list_reverse(t_list **begin_list)
{
    t_list *current = *begin_list;
    t_list *prev = NULL;
    t_list *next = NULL;
    while (current != NULL)
    {
        next = current->next;
        current->next = prev;
        prev = current;
        current = next;
    }
    *begin_list = prev;
}
