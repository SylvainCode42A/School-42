/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_last.c                                     :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 19:19:51 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/13 19:26:17 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

t_list *ft_list_last(t_list *begin_list)
{
    if(!begin_list)
        return NULL;
    t_list *current = begin_list;
    while (current->next != NULL)
    {
        current = current->next;
    }
    return current;
}
