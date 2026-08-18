/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_clear.c                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/14 00:52:58 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 01:18:12 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

void free_fct(void *str)
{
    free(str);
}

void ft_list_clear(t_list *begin_list, void (*free_fct)(void *))
{
    t_list *temp;
    t_list *current = begin_list;
    while (current != NULL)
    {
        temp = current->next;
        free_fct(current->data);
        free(current);
        current = temp;
    }
}
