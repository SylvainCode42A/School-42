/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_sorted_list_merge.c                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/15 17:22:20 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 01:48:04 by sylvain          ###   ########.fr       */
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

int ft_intcmp(void *a, void *b)
{
    int x = *(int *)a;
    int y = *(int *)b;

    return x - y;
}

t_list *create_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

void ft_sorted_list_merge(t_list **begin_list1, t_list *begin_list2, int (*cmp)(void *, void *))
{
    if (!*begin_list1)
    {
        *begin_list1 = begin_list2;
        return ;
    }
    t_list *current1 = *begin_list1;
    t_list *current2 = begin_list2;
    t_list *temp;
    while (current1->next != NULL)
        current1 = current1->next;  
    current1->next = current2;
    current1 = *begin_list1;
    while (current1->next != NULL)
    {
        current2 = current1;
        while (current2 != NULL)
        {
            if (cmp(current1->data, current2->data) > 0)
            {
                temp = current1->data;
                current1->data = current2->data;
                current2->data = temp;
            }
            current2 = current2->next;
        }
        current1 = current1->next;
    }
}

int main(void)
{
    int tab1[3] = {2, 3, 6};
    int tab2[3] = {1, 4, 5};
    t_list *node1 = create_elem(&tab1[0]);
    t_list *node2 = create_elem(&tab1[1]);
    t_list *node3 = create_elem(&tab1[2]);
    node1->next = node2;
    node2->next = node3;
    node3->next = NULL;
    t_list *nodeu1 = create_elem(&tab2[0]);
    t_list *nodeu2 = create_elem(&tab2[1]);
    t_list *nodeu3 = create_elem(&tab2[2]);
    nodeu1->next = nodeu2;
    nodeu2->next = nodeu3;
    nodeu3->next = NULL;
    ft_sorted_list_merge(&node1, nodeu1, ft_intcmp);
    t_list *current = node1;
    while (current != NULL)
    {
        ft_putnbr(*(int *)current->data);
        current = current->next;
    }
    return 0;
}
