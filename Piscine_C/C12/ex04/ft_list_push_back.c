/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_push_back.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 19:35:34 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 00:41:01 by sylvain          ###   ########.fr       */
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

void ft_list_push_back(t_list **begin_list, void *data)
{
    if (!*begin_list)
    {
        *begin_list = ft_create_elem(data);
        return;
    }
    t_list *current = *begin_list;
    t_list *new_node = ft_create_elem(data);
    while (current->next != NULL)
        current = current->next;
    current->next = new_node;
    new_node->next = NULL;
}

int main (void)
{
    int nbr1 = 20;
    int nbr2 = 40;
    int nbr3 = 80;
    int valeur;
    
    t_list *node = NULL;
    ft_list_push_back(&node, &nbr1);
    ft_list_push_back(&node, &nbr2);
    ft_list_push_back(&node, &nbr3);
    t_list *current = node;
    while (current != NULL)
    {
        valeur = *(int *)current->data;
        ft_putnbr(valeur);
        write (1, "\n", 1);
        current = current->next;
    }
    return 0;    
}
