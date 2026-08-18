/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_reverse_fun.c                              :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/15 15:07:16 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/15 16:03:13 by sylvain          ###   ########.fr       */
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

t_list *creat_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

void ft_list_reverse_fun(t_list *begin_list)
{
    int i;
    int len;
    int *tab;

    len = 0;
    i = 0;
    t_list *current = begin_list;
    while (current != NULL)
    {
        len++;
        current = current->next;
    }
    tab = malloc(sizeof(int) * len);
    if (!tab)
        return ;
    current = begin_list;
    while (current != NULL)
    {
        tab[i] = *(int *)current->data;
        current = current->next;
        i++;
    }
    current = begin_list;
    i--;
    while (current != NULL)
    {
        *(int *)current->data = tab[i];
        current = current->next;
        i--;
    }
}

int main(void)
{
    int tab[3] = {1, 2, 3};
    t_list *node1 = creat_elem(&tab[0]);
    t_list *node2 = creat_elem(&tab[1]);
    t_list *node3 = creat_elem(&tab[2]);
    node1->next = node2;
    node2->next = node3;
    node3->next = NULL;
    ft_list_reverse_fun(node1);
    t_list *current = node1;
    while (current != NULL)
    {
        ft_putnbr(*(int *)current->data);
        current = current->next;
    }
    return 0;
}
