/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_push_front.c                               :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 15:55:14 by sylvain           #+#    #+#             */
/*   Updated: 2025/11/10 21:12:07 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

void ft_putnbr(int n)
{
    char c;
    
    if (n >= 10)
        ft_putnbr(n / 10);
    c = (n % 10) + '0';
    write(1, &c, 1);
}

t_list *ft_create_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

void ft_list_push_front(t_list **begin_list, void *data)
{
    t_list *new_node = malloc(sizeof(*new_node));
    if (!new_node)
        return;
    new_node->data = data;
    new_node->next = *begin_list;
    *begin_list = new_node;
}

int main (void)
{
    int tab[3] = {1, 2, 3};
    int valeur;

    t_list *node = NULL;
    ft_list_push_front(&node, &tab[0]);
    ft_list_push_front(&node, &tab[1]);
    ft_list_push_front(&node, &tab[2]);
    t_list *current = node;
    while (current != NULL)
    {
        valeur = *(int *)(current->data);
        ft_putnbr(valeur);
        write(1, "\n", 1);
        current = current->next;
    }
    return 0;
}
