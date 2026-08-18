/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_foreach.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/14 13:32:14 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 14:03:11 by sylvain          ###   ########.fr       */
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

void swap_fct(void *data)
{
    int value = *(int *)data;
    ft_putnbr(value);
    write (1, "\n", 1);
}

t_list *creat_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

void ft_list_foreach(t_list *begin_list, void (*f)(void *))
{
    t_list *current = begin_list;
    while (current != NULL)
    {
        f(current->data);
        current = current->next;
    }
}

int main (void)
{
    int nbr1;
    int nbr2;

    nbr1 = 10;
    nbr2 = 20;
    t_list *node1 = creat_elem(&nbr1);
    t_list *node2 = creat_elem(&nbr2);
    node1->next = node2;
    node2->next = NULL;
    ft_list_foreach(node1, &swap_fct);
    return 0;
}